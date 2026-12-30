"""
Core Uploader Engine for Databricks Audio Auto-Uploader
Quản lý kết nối Databricks REST API, đồng bộ file âm thanh, tiến trình nền và quản lý cấu hình.
"""

import os
import time
import json
import threading
import requests
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, List, Optional, Tuple

import database

CONFIG_FILE = os.path.join(os.path.dirname(__file__), "config.json")

DEFAULT_CONFIG = {
    "databricks_host": "https://dbc-7229f336-5d30.cloud.databricks.com",
    "databricks_token": "",
    "local_folder": r"D:\Ai\BD2\15.8\TH_miniapp_upload_databrick",
    "volume_path": "/Volumes/audio/default/audio_files",
    "file_extensions": [".mp3", ".wav", ".m4a", ".flac", ".ogg", ".aac"],
    "auto_sync_enabled": False,
    "auto_sync_interval_minutes": 60,
    "last_sync_time": None
}

class DatabricksUploaderCore:
    def __init__(self):
        self.config = self.load_config()
        self.is_uploading = False
        self.current_upload_file = ""
        self.upload_progress_pct = 0
        self.upload_speed_text = ""
        self.stop_requested = False
        self.auto_sync_thread = None
        self.auto_sync_running = False
        self.lock = threading.Lock()
        
        # Khởi động thread auto-sync nếu được kích hoạt
        if self.config.get("auto_sync_enabled"):
            self.start_auto_sync_daemon()

    def load_config(self) -> Dict[str, Any]:
        """Đọc file config.json hoặc trả về cấu hình mặc định"""
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                    cfg = json.load(f)
                    # Merge with default config
                    for k, v in DEFAULT_CONFIG.items():
                        if k not in cfg:
                            cfg[k] = v
                    return cfg
            except Exception as e:
                database.log_event("ERROR", f"Không đọc được config.json: {e}")
        return DEFAULT_CONFIG.copy()

    def save_config(self, new_config: Dict[str, Any]):
        """Lưu cấu hình mới vào config.json"""
        with self.lock:
            self.config.update(new_config)
            with open(CONFIG_FILE, "w", encoding="utf-8") as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            database.log_event("INFO", "Đã cập nhật cấu hình hệ thống.")

    def get_auth_headers(self) -> Dict[str, str]:
        """Tạo headers xác thực Databricks"""
        token = self.config.get("databricks_token", "").strip()
        return {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/octet-stream"
        }

    def test_connection(self, host: Optional[str] = None, token: Optional[str] = None) -> Tuple[bool, str]:
        """Kiểm tra kết nối và tính hợp lệ của Token với Databricks"""
        target_host = (host or self.config.get("databricks_host", "")).rstrip("/")
        target_token = (token if token is not None else self.config.get("databricks_token", "")).strip()

        if not target_host:
            return False, "Chưa nhập Databricks Workspace URL."
        if not target_token:
            return False, "Chưa nhập Personal Access Token."

        headers = {
            "Authorization": f"Bearer {target_token}"
        }

        try:
            # 1. Kiểm tra xác thực qua endpoint người dùng hiện tại
            url = f"{target_host}/api/2.0/preview/scim/v2/Me"
            resp = requests.get(url, headers=headers, timeout=15)

            if resp.status_code == 200:
                user_info = resp.json()
                user_name = user_info.get("userName", "Authenticated User")
                msg = f"Kết nối Databricks thành công! Tài khoản: {user_name}"
                database.log_event("SUCCESS", msg)
                return True, msg
            elif resp.status_code == 403 or resp.status_code == 401:
                # Thử endpoint thay thế nếu SCIM bị tắt
                alt_url = f"{target_host}/api/2.0/clusters/list"
                alt_resp = requests.get(alt_url, headers=headers, timeout=15)
                if alt_resp.status_code in [200, 400]:
                    msg = "Kết nối Databricks thành công (Xác thực hợp lệ)."
                    database.log_event("SUCCESS", msg)
                    return True, msg
                return False, f"Token không hợp lệ hoặc đã hết hạn (Mã lỗi {resp.status_code})."
            else:
                return False, f"Không thể xác thực: HTTP {resp.status_code} - {resp.text[:100]}"
        except requests.exceptions.Timeout:
            return False, "Hết thời gian chờ kết nối (Timeout) tới Databricks Workspace."
        except Exception as e:
            return False, f"Lỗi kết nối mạng: {str(e)}"

    def scan_local_files(self) -> List[Dict[str, Any]]:
        """Quét và phân tích trạng thái tất cả file âm thanh trong folder nguồn"""
        folder = self.config.get("local_folder", "").strip()
        extensions = [ext.lower() for ext in self.config.get("file_extensions", DEFAULT_CONFIG["file_extensions"])]
        
        if not os.path.exists(folder):
            return []

        tracker_map = database.get_file_tracker_map()
        file_list = []

        try:
            p = Path(folder)
            for item in p.iterdir():
                if item.is_file() and item.suffix.lower() in extensions:
                    file_stat = item.stat()
                    full_path = str(item.resolve())
                    file_size = file_stat.st_size
                    file_mtime = file_stat.st_mtime
                    mtime_dt = datetime.fromtimestamp(file_mtime).strftime("%Y-%m-%d %H:%M:%S")

                    # Xác định trạng thái so với lịch sử
                    status = "PENDING"
                    uploaded_at = None
                    volume_dest = f"{self.config.get('volume_path', '').rstrip('/')}/{item.name}"

                    if full_path in tracker_map:
                        prev = tracker_map[full_path]
                        if prev["status"] == "SUCCESS":
                            if prev["file_size"] == file_size and abs(prev["file_mtime"] - file_mtime) < 1.0:
                                status = "UPLOADED"
                                uploaded_at = prev["uploaded_at"]
                            else:
                                status = "MODIFIED"
                        elif prev["status"] == "FAILED":
                            status = "FAILED"

                    file_list.append({
                        "file_name": item.name,
                        "local_path": full_path,
                        "file_size": file_size,
                        "file_size_mb": round(file_size / (1024 * 1024), 2),
                        "file_mtime": file_mtime,
                        "file_mtime_str": mtime_dt,
                        "status": status,
                        "uploaded_at": uploaded_at,
                        "volume_path": volume_dest,
                        "extension": item.suffix.lower()
                    })
        except Exception as e:
            database.log_event("ERROR", f"Lỗi khi quét thư mục {folder}: {e}")

        # Sắp xếp theo tên file
        file_list.sort(key=lambda x: x["file_name"].lower())
        return file_list

    def upload_single_file(self, local_path_str: str) -> Tuple[bool, str]:
        """Upload một file cụ thể lên Databricks Volume qua REST API"""
        file_path = Path(local_path_str)
        if not file_path.exists():
            return False, f"File không tồn tại: {local_path_str}"

        host = self.config.get("databricks_host", "").rstrip("/")
        token = self.config.get("databricks_token", "").strip()
        volume_dir = self.config.get("volume_path", "").rstrip("/")

        if not host or not token:
            return False, "Thiếu thông tin Databricks Host hoặc Token."

        filename = file_path.name
        volume_file_path = f"{volume_dir}/{filename}"
        url = f"{host}/api/2.0/fs/files{volume_file_path}"
        
        file_stat = file_path.stat()
        file_size = file_stat.st_size
        file_mtime = file_stat.st_mtime

        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/octet-stream"
        }

        database.log_event("INFO", f"Đang upload: {filename} ({file_size/1024/1024:.2f} MB) lên {volume_file_path}")
        start_time = time.time()

        try:
            with open(file_path, "rb") as f:
                response = requests.put(
                    url,
                    headers=headers,
                    data=f,
                    timeout=360
                )
            
            duration = round(time.time() - start_time, 2)

            if response.status_code in [200, 201, 204]:
                database.record_upload(
                    file_name=filename,
                    local_path=local_path_str,
                    file_size=file_size,
                    file_mtime=file_mtime,
                    volume_path=volume_file_path,
                    status="SUCCESS",
                    duration_seconds=duration
                )
                msg = f"Đã upload thành công {filename} lên Databricks ({duration}s)"
                database.log_event("SUCCESS", msg)
                return True, msg
            else:
                err_msg = f"HTTP {response.status_code}: {response.text[:200]}"
                database.record_upload(
                    file_name=filename,
                    local_path=local_path_str,
                    file_size=file_size,
                    file_mtime=file_mtime,
                    volume_path=volume_file_path,
                    status="FAILED",
                    duration_seconds=duration,
                    error_message=err_msg
                )
                database.log_event("ERROR", f"Upload thất bại {filename}: {err_msg}")
                return False, err_msg
        except Exception as e:
            duration = round(time.time() - start_time, 2)
            err_msg = str(e)
            database.record_upload(
                file_name=filename,
                local_path=local_path_str,
                file_size=file_size,
                file_mtime=file_mtime,
                volume_path=volume_file_path,
                status="FAILED",
                duration_seconds=duration,
                error_message=err_msg
            )
            database.log_event("ERROR", f"Ngoại lệ khi upload {filename}: {err_msg}")
            return False, err_msg

    def sync_all_pending_files(self) -> Dict[str, Any]:
        """Quét và upload tất cả file chưa upload hoặc đã thay đổi"""
        with self.lock:
            if self.is_uploading:
                return {"status": "already_running", "message": "Quá trình upload đang được thực hiện."}
            self.is_uploading = True
            self.stop_requested = False

        def _worker():
            try:
                files = self.scan_local_files()
                to_upload = [f for f in files if f["status"] in ["PENDING", "MODIFIED", "FAILED"]]
                total_to_upload = len(to_upload)

                if total_to_upload == 0:
                    database.log_event("INFO", "Tất cả các file âm thanh đều đã được đồng bộ.")
                    self.config["last_sync_time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    self.save_config({"last_sync_time": self.config["last_sync_time"]})
                    return

                database.log_event("INFO", f"Bắt đầu đồng bộ hàng loạt: {total_to_upload} file cần upload.")
                
                success_count = 0
                failed_count = 0

                for idx, file_item in enumerate(to_upload):
                    if self.stop_requested:
                        database.log_event("WARNING", "Tiến trình upload đã bị người dùng dừng lại.")
                        break

                    self.current_upload_file = file_item["file_name"]
                    self.upload_progress_pct = int(((idx) / total_to_upload) * 100)
                    
                    ok, _ = self.upload_single_file(file_item["local_path"])
                    if ok:
                        success_count += 1
                    else:
                        failed_count += 1
                    
                    self.upload_progress_pct = int(((idx + 1) / total_to_upload) * 100)

                self.config["last_sync_time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.save_config({"last_sync_time": self.config["last_sync_time"]})
                database.log_event("SUCCESS", f"Hoàn tất đồng bộ: {success_count} thành công, {failed_count} thất bại.")
            finally:
                with self.lock:
                    self.is_uploading = False
                    self.current_upload_file = ""
                    self.upload_progress_pct = 100

        t = threading.Thread(target=_worker, daemon=True)
        t.start()
        return {"status": "started", "message": "Đã khởi chạy tiến trình upload nền."}

    def start_auto_sync_daemon(self):
        """Khởi động luồng chạy tự động ngầm theo chu kỳ"""
        if self.auto_sync_running:
            return
        
        self.auto_sync_running = True
        
        def _daemon_loop():
            database.log_event("INFO", "Đã kích hoạt dịch vụ Auto-Sync tự động ngầm.")
            while self.auto_sync_running:
                interval_min = max(1, self.config.get("auto_sync_interval_minutes", 60))
                # Ngủ từng giây để có thể dừng linh hoạt
                for _ in range(interval_min * 60):
                    if not self.auto_sync_running:
                        break
                    time.sleep(1)

                if self.auto_sync_running and self.config.get("auto_sync_enabled"):
                    database.log_event("INFO", "[Auto-Sync] Bắt đầu chu kỳ quét và tải lên tự động...")
                    self.sync_all_pending_files()

        self.auto_sync_thread = threading.Thread(target=_daemon_loop, daemon=True)
        self.auto_sync_thread.start()

    def stop_auto_sync_daemon(self):
        """Dừng luồng chạy tự động"""
        self.auto_sync_running = False
        database.log_event("INFO", "Đã tắt chế độ tự động đồng bộ Auto-Sync.")

# Singleton Instance
uploader_core = DatabricksUploaderCore()

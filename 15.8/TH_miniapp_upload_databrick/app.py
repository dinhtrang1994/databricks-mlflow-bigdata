"""
FastAPI Server & REST API for Databricks Audio Auto-Uploader Web MiniApp
"""

import os
import uvicorn
from typing import Dict, Any, Optional
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException, Body
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware

import database
from core_uploader import uploader_core

app = FastAPI(
    title="Databricks Audio Auto-Uploader MiniApp",
    description="Ứng dụng quản lý & tự động đồng bộ file âm thanh từ máy tính lên Databricks Volume",
    version="1.0.0"
)

# Kích hoạt CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount thư mục static
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
os.makedirs(STATIC_DIR, exist_ok=True)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/")
def root():
    """Chuyển hướng trang chủ về giao diện Web MiniApp"""
    return RedirectResponse(url="/static/index.html")

# --- Pydantic Models ---
class ConfigUpdateModel(BaseModel):
    databricks_host: str
    databricks_token: str
    local_folder: str
    volume_path: str
    file_extensions: list
    auto_sync_enabled: bool
    auto_sync_interval_minutes: int

class SingleFileUploadModel(BaseModel):
    local_path: str

class TestConnectionModel(BaseModel):
    databricks_host: Optional[str] = None
    databricks_token: Optional[str] = None

# --- API Endpoints ---

@app.get("/api/config")
def get_config():
    """Lấy thông tin cấu hình hiện tại (Ẩn một phần token vì lý do bảo mật nếu muốn)"""
    cfg = uploader_core.load_config()
    # Mask token khi gửi về frontend nếu cần hiển thị an toàn
    return {"status": "success", "data": cfg}

@app.post("/api/config")
def update_config(payload: ConfigUpdateModel):
    """Cập nhật cấu hình hệ thống"""
    new_data = payload.dict()
    uploader_core.save_config(new_data)
    
    # Bật hoặc tắt auto-sync thread
    if new_data.get("auto_sync_enabled"):
        uploader_core.start_auto_sync_daemon()
    else:
        uploader_core.stop_auto_sync_daemon()
        
    return {"status": "success", "message": "Đã lưu cấu hình thành công!"}

@app.post("/api/test-connection")
def test_connection(payload: TestConnectionModel):
    """Kiểm tra kết nối tới Databricks"""
    ok, msg = uploader_core.test_connection(payload.databricks_host, payload.databricks_token)
    return {"success": ok, "message": msg}

@app.get("/api/files")
def list_local_files():
    """Quét và phân loại trạng thái toàn bộ file âm thanh trong thư mục"""
    files = uploader_core.scan_local_files()
    total_files = len(files)
    uploaded_files = len([f for f in files if f["status"] == "UPLOADED"])
    pending_files = total_files - uploaded_files
    total_size_mb = sum(f["file_size_mb"] for f in files)
    
    return {
        "status": "success",
        "summary": {
            "total_files": total_files,
            "uploaded_files": uploaded_files,
            "pending_files": pending_files,
            "total_size_mb": round(total_size_mb, 2)
        },
        "files": files
    }

@app.post("/api/upload-all")
def upload_all_pending():
    """Kích hoạt upload toàn bộ các file chưa đồng bộ"""
    res = uploader_core.sync_all_pending_files()
    return res

@app.post("/api/upload-file")
def upload_single_file(payload: SingleFileUploadModel):
    """Upload một file âm thanh đơn lẻ"""
    ok, msg = uploader_core.upload_single_file(payload.local_path)
    return {"success": ok, "message": msg}

@app.get("/api/status")
def get_runtime_status():
    """Lấy trạng thái thực thi hiện tại (Tiến độ upload, file đang xử lý)"""
    return {
        "is_uploading": uploader_core.is_uploading,
        "current_file": uploader_core.current_upload_file,
        "progress_pct": uploader_core.upload_progress_pct,
        "auto_sync_enabled": uploader_core.config.get("auto_sync_enabled", False),
        "last_sync_time": uploader_core.config.get("last_sync_time")
    }

@app.get("/api/logs")
def get_logs(limit: int = 80):
    """Lấy nhật ký hệ thống gần nhất"""
    logs = database.get_recent_logs(limit=limit)
    return {"status": "success", "logs": logs}

@app.post("/api/logs/clear")
def clear_system_logs():
    """Xóa sạch nhật ký"""
    database.clear_logs()
    return {"status": "success", "message": "Đã xóa toàn bộ nhật ký."}

@app.get("/api/history")
def get_upload_history():
    """Lấy danh sách các file đã từng upload thành công"""
    history = database.get_upload_history(limit=150)
    return {"status": "success", "history": history}

@app.post("/api/history/clear")
def clear_history():
    """Xóa dữ liệu theo dõi upload"""
    database.clear_upload_history()
    database.log_event("WARNING", "Đã xóa toàn bộ lịch sử đồng bộ.")
    return {"status": "success", "message": "Đã xóa lịch sử upload."}

@app.post("/api/auto-sync/toggle")
def toggle_auto_sync():
    """Bật / Tắt chế độ tự động đồng bộ"""
    current = uploader_core.config.get("auto_sync_enabled", False)
    new_val = not current
    uploader_core.save_config({"auto_sync_enabled": new_val})
    
    if new_val:
        uploader_core.start_auto_sync_daemon()
    else:
        uploader_core.stop_auto_sync_daemon()
        
    return {"status": "success", "auto_sync_enabled": new_val}

if __name__ == "__main__":
    # Khởi chạy server local tại cổng 8765
    port = 8765
    print(f"🚀 Đang khởi động Databricks Audio Auto-Uploader MiniApp tại http://127.0.0.1:{port}")
    uvicorn.run("app:app", host="127.0.0.1", port=port, reload=False)

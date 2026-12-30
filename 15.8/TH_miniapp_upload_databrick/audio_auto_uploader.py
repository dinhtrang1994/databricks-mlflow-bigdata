#!/usr/bin/env python3
"""
Databricks Audio Auto-Uploader (CLI Script)
Tự động quét và đồng bộ file MP3/Audio từ folder local lên Databricks Unity Catalog Volume.
Thích hợp chạy định kỳ qua Windows Task Scheduler hoặc dòng lệnh.
"""

import os
import sys
import time
from core_uploader import uploader_core
import database

def main():
    print("=" * 60)
    print("🚀 DATABRICKS AUDIO AUTO-UPLOADER (CLI MODE)")
    print("=" * 60)

    cfg = uploader_core.load_config()
    host = cfg.get("databricks_host", "")
    token = cfg.get("databricks_token", "")
    folder = cfg.get("local_folder", "")
    volume_path = cfg.get("volume_path", "")

    if not token or token == "YOUR_PERSONAL_ACCESS_TOKEN_HERE":
        print("\n❌ LỖI: Chưa cấu hình DATABRICKS_TOKEN hợp lệ!")
        print("💡 Hướng dẫn:")
        print("1. Chạy 'run_web_miniapp.bat' hoặc 'run_desktop_gui.bat' để nhập token.")
        print("2. Hoặc chỉnh sửa trực tiếp token trong file 'config.json'.\n")
        sys.exit(1)

    print(f"📡 Databricks Workspace: {host}")
    print(f"📁 Local Audio Folder:   {folder}")
    print(f"☁️ Target Volume:        {volume_path}")
    print("-" * 60)

    # 1. Kiểm tra kết nối
    print("🔍 Đang kiểm tra xác thực Databricks Token...")
    ok, msg = uploader_core.test_connection()
    if not ok:
        print(f"❌ Xác thực thất bại: {msg}")
        sys.exit(1)
    print(f"✅ {msg}\n")

    # 2. Quét file
    print("📂 Đang quét danh sách file âm thanh cục bộ...")
    files = uploader_core.scan_local_files()
    to_upload = [f for f in files if f["status"] in ["PENDING", "MODIFIED", "FAILED"]]

    print(f"📊 Tổng số file tìm thấy: {len(files)} file")
    print(f"⚡ Số file cần đồng bộ:    {len(to_upload)} file\n")

    if not to_upload:
        print("✨ Tất cả các file âm thanh đều đã được đồng bộ lên Databricks. Không có file mới.")
        print("=" * 60)
        return

    # 3. Tiến hành upload
    success_count = 0
    failed_count = 0

    for idx, f in enumerate(to_upload, 1):
        print(f"[{idx}/{len(to_upload)}] 📤 Đang upload: {f['file_name']} ({f['file_size_mb']} MB)...")
        success, res_msg = uploader_core.upload_single_file(f["local_path"])
        if success:
            print(f"       ✅ Thành công -> {f['volume_path']}")
            success_count += 1
        else:
            print(f"       ❌ Thất bại: {res_msg}")
            failed_count += 1

    print("\n" + "=" * 60)
    print(f"🎉 HOÀN TẤT: {success_count}/{len(to_upload)} file đã upload thành công.")
    if failed_count > 0:
        print(f"⚠️ Có {failed_count} file gặp lỗi. Vui lòng kiểm tra lại nhật ký trong MiniApp.")
    print("=" * 60)

if __name__ == "__main__":
    main()
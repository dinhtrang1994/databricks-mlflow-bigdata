"""
Database Manager for Databricks Audio Auto-Uploader MiniApp
Sử dụng SQLite với cấu hình WAL Mode, Thread-safe và Auto-recovery
"""

import sqlite3
import os
import json
from datetime import datetime
from typing import List, Dict, Any, Optional

DB_FILE = os.path.join(os.path.dirname(__file__), "uploader.db")

def get_db_connection():
    """Tạo kết nối tới SQLite với timeout 30s và bật WAL mode"""
    conn = sqlite3.connect(DB_FILE, timeout=30.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def init_db():
    """Khởi tạo cấu trúc các bảng dữ liệu"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Bảng cấu hình hệ thống
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS system_config (
        key TEXT PRIMARY KEY,
        value TEXT NOT NULL,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)
    
    # Bảng theo dõi lịch sử upload file
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS upload_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        file_name TEXT NOT NULL,
        local_path TEXT NOT NULL UNIQUE,
        file_size INTEGER NOT NULL,
        file_mtime REAL NOT NULL,
        volume_path TEXT NOT NULL,
        status TEXT NOT NULL, -- 'SUCCESS', 'FAILED', 'IN_PROGRESS', 'SKIPPED'
        uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        duration_seconds REAL DEFAULT 0,
        error_message TEXT
    );
    """)
    
    # Bảng nhật ký sự kiện hệ thống
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS system_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        level TEXT NOT NULL, -- 'INFO', 'SUCCESS', 'WARNING', 'ERROR'
        message TEXT NOT NULL,
        details TEXT
    );
    """)
    
    conn.commit()
    conn.close()

def log_event(level: str, message: str, details: str = ""):
    """Ghi nhận sự kiện vào nhật ký hệ thống"""
    try:
        conn = get_db_connection()
        conn.execute(
            "INSERT INTO system_logs (level, message, details) VALUES (?, ?, ?)",
            (level, message, details)
        )
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"[DB LOG ERROR] {e}")

def get_recent_logs(limit: int = 100) -> List[Dict[str, Any]]:
    """Lấy danh sách log mới nhất"""
    conn = get_db_connection()
    cursor = conn.execute(
        "SELECT id, timestamp, level, message, details FROM system_logs ORDER BY id DESC LIMIT ?",
        (limit,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def clear_logs():
    """Xóa sạch nhật ký"""
    conn = get_db_connection()
    conn.execute("DELETE FROM system_logs")
    conn.commit()
    conn.close()

def record_upload(
    file_name: str,
    local_path: str,
    file_size: int,
    file_mtime: float,
    volume_path: str,
    status: str,
    duration_seconds: float = 0,
    error_message: str = ""
):
    """Ghi nhận hoặc cập nhật kết quả upload một file"""
    conn = get_db_connection()
    conn.execute("""
    INSERT INTO upload_history 
        (file_name, local_path, file_size, file_mtime, volume_path, status, uploaded_at, duration_seconds, error_message)
    VALUES (?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP, ?, ?)
    ON CONFLICT(local_path) DO UPDATE SET
        file_size = excluded.file_size,
        file_mtime = excluded.file_mtime,
        volume_path = excluded.volume_path,
        status = excluded.status,
        uploaded_at = CURRENT_TIMESTAMP,
        duration_seconds = excluded.duration_seconds,
        error_message = excluded.error_message;
    """, (file_name, local_path, file_size, file_mtime, volume_path, status, duration_seconds, error_message))
    conn.commit()
    conn.close()

def get_upload_history(limit: int = 200) -> List[Dict[str, Any]]:
    """Lấy toàn bộ lịch sử upload"""
    conn = get_db_connection()
    cursor = conn.execute(
        "SELECT * FROM upload_history ORDER BY uploaded_at DESC LIMIT ?",
        (limit,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_file_tracker_map() -> Dict[str, Dict[str, Any]]:
    """Lấy map tra cứu trạng thái file đã upload theo local_path"""
    conn = get_db_connection()
    cursor = conn.execute("SELECT local_path, file_size, file_mtime, status, uploaded_at, volume_path FROM upload_history")
    rows = cursor.fetchall()
    conn.close()
    return {row["local_path"]: dict(row) for row in rows}

def clear_upload_history():
    """Xóa toàn bộ lịch sử upload"""
    conn = get_db_connection()
    conn.execute("DELETE FROM upload_history")
    conn.commit()
    conn.close()

# Tự động khởi tạo DB khi nạp module
init_db()

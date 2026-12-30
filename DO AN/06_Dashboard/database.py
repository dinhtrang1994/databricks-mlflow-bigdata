"""
Samsung SCM Late Delivery Risk Mini App - Local SQLite Database Engine
Tuân thủ tiêu chuẩn kỹ năng web-miniapp-developer:
- Chế độ WAL (Write-Ahead Logging) tăng tốc đọc/ghi đồng thời
- Timeout 30.0s chống Database Locked
- Ràng buộc khóa ngoại PRAGMA foreign_keys = ON
- Lưu trữ 2 bảng:
  1. tracked_shipments: Sổ theo dõi vận đơn vận hành cục bộ (Local Operational Tracker)
  2. gold_shipments: Bảng trích xuất Gold Delta Table từ Databricks Lakehouse
"""

import sqlite3
import os
from datetime import datetime

DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scm_tracking.db")

def get_db_connection():
    """Tạo kết nối chuẩn SQLite theo kỹ năng web-miniapp-developer"""
    conn = sqlite3.connect(DB_FILE, timeout=30.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def init_db():
    """Khởi tạo cấu trúc bảng và nạp dữ liệu mẫu ban đầu"""
    conn = get_db_connection()
    cursor = conn.cursor()

    # 1. BẢNG SỔ THEO DÕI VẬN ĐƠN CỤC BỘ (OPERATIONAL TRACKER)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tracked_shipments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tracking_code TEXT UNIQUE NOT NULL,
        product TEXT NOT NULL,
        facility TEXT NOT NULL,
        destination TEXT NOT NULL,
        mode TEXT NOT NULL,
        carrier TEXT NOT NULL,
        order_value REAL NOT NULL,
        risk_score REAL NOT NULL,
        status TEXT NOT NULL,
        recommendation TEXT,
        action_taken TEXT DEFAULT 'Đang giám sát',
        created_at TEXT NOT NULL
    );
    """)

    # 2. BẢNG LÔ HÀNG GIÁ TRỊ CAO (TRÍCH XUẤT TỪ GOLD DELTA TABLE LAKEHOUSE)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS gold_shipments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        shipment_id TEXT UNIQUE NOT NULL,
        product_name TEXT NOT NULL,
        category TEXT NOT NULL,
        origin_facility TEXT NOT NULL,
        destination_market TEXT NOT NULL,
        shipping_mode TEXT NOT NULL,
        carrier TEXT NOT NULL,
        order_value_usd REAL NOT NULL,
        distance_km REAL NOT NULL,
        scheduled_days INTEGER NOT NULL,
        congestion_index REAL NOT NULL,
        iot_shock INTEGER NOT NULL,
        iot_temp INTEGER NOT NULL,
        risk_score REAL NOT NULL,
        risk_level TEXT NOT NULL,
        action_status TEXT NOT NULL
    );
    """)

    # Nạp dữ liệu mẫu cho tracked_shipments nếu rỗng
    cursor.execute("SELECT COUNT(*) as count FROM tracked_shipments")
    row = cursor.fetchone()
    if row and row['count'] == 0:
        sample_tracked = [
            (
                "SS-2026-90421", "Samsung 3nm Exynos SoC Wafer Box", "Samsung Austin Semiconductor (Mỹ)",
                "East Asia", "Air Express (Direct Cargo)", "Samsung SDS Cello",
                485200.0, 18.5, "AN TOÀN", "Duy trì hành trình hiện tại", "Đã điều phối luồng xanh",
                datetime.now().strftime("%Y-%m-%d %H:%M")
            ),
            (
                "SS-2026-90422", "Galaxy S26 Ultra 1TB", "SEVT Thái Nguyên Complex (Việt Nam)",
                "North America", "Ocean Container FCL", "FedEx Supply Chain",
                420000.0, 98.8, "RỦI RO CAO", "Nâng hạng Air Express khẩn cấp & Cảnh báo SLA 48h", "Chờ can thiệp",
                datetime.now().strftime("%Y-%m-%d %H:%M")
            ),
            (
                "SS-2026-90423", "Galaxy Z Fold7 1TB", "SEV Bắc Ninh Complex (Việt Nam)",
                "Western Europe", "Air Standard (Consolidated)", "DHL Global Forwarding",
                375000.0, 84.2, "RỦI RO CAO", "Cảnh báo đối tác trước 48h tránh phạt vi phạm SLA", "Chờ can thiệp",
                datetime.now().strftime("%Y-%m-%d %H:%M")
            ),
            (
                "SS-2026-90424", "Neo QLED 8K Smart TV 75 inch", "SEHC TP. Hồ Chí Minh High-Tech Park",
                "Southeast Asia", "Cross-Border High-Speed Trucking", "CJ Logistics Global",
                128000.0, 32.4, "AN TOÀN", "Duy trì thông quan đường bộ", "Đang vận chuyển",
                datetime.now().strftime("%Y-%m-%d %H:%M")
            ),
            (
                "SS-2026-90425", "Enterprise NVMe SSD 16TB", "Samsung Gumi Smart City (Hàn Quốc)",
                "North America", "Ocean Container FCL", "UPS Supply Chain Solutions",
                460000.0, 91.5, "RỦI RO CAO", "Kích hoạt kho đệm vệ tinh tại Los Angeles Hub", "Chờ can thiệp",
                datetime.now().strftime("%Y-%m-%d %H:%M")
            )
        ]
        cursor.executemany("""
        INSERT INTO tracked_shipments (
            tracking_code, product, facility, destination, mode, carrier,
            order_value, risk_score, status, recommendation, action_taken, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, sample_tracked)
        conn.commit()

    # Nạp dữ liệu mẫu cho gold_shipments nếu rỗng (Trích xuất từ Gold Delta Table Databricks)
    cursor.execute("SELECT COUNT(*) as count FROM gold_shipments")
    row_gold = cursor.fetchone()
    if row_gold and row_gold['count'] == 0:
        sample_gold = [
            (
                "SEC-GOLD-00101", "Samsung 3nm Exynos SoC Wafer Box", "Semiconductor Wafer",
                "Samsung Austin Semiconductor (Mỹ)", "East Asia", "Air Express (Direct Cargo)",
                "Samsung SDS Cello", 495000.0, 11200.0, 3, 0.25, 0, 0, 16.8, "AN TOÀN", "Đang vận chuyển ưu tiên"
            ),
            (
                "SEC-GOLD-00102", "Samsung 3nm Exynos SoC Wafer Box", "Semiconductor Wafer",
                "Samsung Austin Semiconductor (Mỹ)", "North America", "Ocean Container FCL",
                "FedEx Supply Chain", 482000.0, 8900.0, 24, 0.88, 1, 0, 96.5, "RỦI RO CAO", "Cần điều chuyển khẩn"
            ),
            (
                "SEC-GOLD-00103", "Galaxy S26 Ultra 1TB Flagship", "Flagship Smartphone",
                "SEVT Thái Nguyên Complex (Việt Nam)", "North America", "Ocean Container FCL",
                "FedEx Supply Chain", 445000.0, 13450.0, 28, 0.92, 1, 1, 98.4, "RỦI RO CAO", "Chờ nâng hạng bay"
            ),
            (
                "SEC-GOLD-00104", "Galaxy S26 Ultra 1TB Flagship", "Flagship Smartphone",
                "SEVT Thái Nguyên Complex (Việt Nam)", "Western Europe", "Air Standard (Consolidated)",
                "DHL Global Forwarding", 412000.0, 10200.0, 8, 0.78, 1, 0, 94.6, "RỦI RO CAO", "Cảnh báo SLA B2B"
            ),
            (
                "SEC-GOLD-00105", "Galaxy Z Fold7 1TB Foldable", "Foldable Smartphone",
                "SEV Bắc Ninh Complex (Việt Nam)", "Western Europe", "Air Standard (Consolidated)",
                "DHL Global Forwarding", 389000.0, 9950.0, 7, 0.85, 0, 1, 88.2, "RỦI RO CAO", "Cảnh báo SLA B2B"
            ),
            (
                "SEC-GOLD-00106", "Galaxy Z Fold7 1TB Foldable", "Foldable Smartphone",
                "SEV Bắc Ninh Complex (Việt Nam)", "East Asia", "Air Express (Direct Cargo)",
                "Samsung SDS Cello", 365000.0, 3100.0, 2, 0.30, 0, 0, 21.4, "AN TOÀN", "Đã thông quan"
            ),
            (
                "SEC-GOLD-00107", "Enterprise NVMe SSD 16TB", "Storage Module",
                "Samsung Gumi Smart City (Hàn Quốc)", "North America", "Ocean Container FCL",
                "UPS Supply Chain Solutions", 478000.0, 10800.0, 25, 0.81, 1, 0, 93.8, "RỦI RO CAO", "Kích hoạt kho đệm"
            ),
            (
                "SEC-GOLD-00108", "Enterprise NVMe SSD 16TB", "Storage Module",
                "Samsung Gumi Smart City (Hàn Quốc)", "Australia & New Zealand", "Air Express (Direct Cargo)",
                "Samsung SDS Cello", 420000.0, 8400.0, 4, 0.35, 0, 0, 26.5, "AN TOÀN", "Đang vận chuyển"
            ),
            (
                "SEC-GOLD-00109", "Neo QLED 8K Smart TV 75 inch", "Display Device",
                "SEHC TP. Hồ Chí Minh High-Tech Park", "North America", "Ocean Container FCL",
                "CJ Logistics Global", 295000.0, 14100.0, 32, 0.79, 1, 0, 91.2, "RỦI RO CAO", "Cần điều phối kho"
            ),
            (
                "SEC-GOLD-00110", "Neo QLED 8K Smart TV 75 inch", "Display Device",
                "SEHC TP. Hồ Chí Minh High-Tech Park", "Southeast Asia", "Cross-Border High-Speed Trucking",
                "CJ Logistics Global", 185000.0, 1600.0, 4, 0.40, 0, 0, 34.2, "AN TOÀN", "Đang trên đường bộ"
            )
        ]
        cursor.executemany("""
        INSERT INTO gold_shipments (
            shipment_id, product_name, category, origin_facility, destination_market,
            shipping_mode, carrier, order_value_usd, distance_km, scheduled_days,
            congestion_index, iot_shock, iot_temp, risk_score, risk_level, action_status
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, sample_gold)
        conn.commit()

    conn.close()

# ==========================================
# CÁC HÀM XỬ LÝ SỔ THEO DÕI VẬN ĐƠN (TRACKED)
# ==========================================

def get_all_shipments():
    """Lấy toàn bộ danh sách vận đơn theo dõi"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tracked_shipments ORDER BY id DESC")
    rows = cursor.fetchall()
    shipments = [dict(row) for row in rows]
    conn.close()
    return shipments

def add_shipment(tracking_code, product, facility, destination, mode, carrier, order_value, risk_score, status, recommendation):
    """Thêm một vận đơn vào CSDL theo dõi"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO tracked_shipments (
        tracking_code, product, facility, destination, mode, carrier,
        order_value, risk_score, status, recommendation, action_taken, created_at
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Chờ can thiệp', ?)
    """, (
        tracking_code, product, facility, destination, mode, carrier,
        order_value, risk_score, status, recommendation, datetime.now().strftime("%Y-%m-%d %H:%M")
    ))
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return new_id

def resolve_shipment(shipment_id, action_text="Đã điều chuyển Air Express & Kích hoạt SLA"):
    """Cập nhật trạng thái xử lý khẩn cấp một vận đơn"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    UPDATE tracked_shipments
    SET action_taken = ?, status = 'ĐÃ XỬ LÝ (AN TOÀN)'
    WHERE id = ?
    """, (action_text, shipment_id))
    conn.commit()
    conn.close()

def delete_shipment(shipment_id):
    """Xóa một vận đơn khỏi danh sách theo dõi"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tracked_shipments WHERE id = ?", (shipment_id,))
    conn.commit()
    conn.close()

# ==========================================
# CÁC HÀM XỬ LÝ BẢNG GOLD DELTA TABLE
# ==========================================

def get_gold_shipments(facility=None, risk_level=None):
    """Lấy danh sách lô hàng giá trị cao từ Gold Delta Table có hỗ trợ bộ lọc"""
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM gold_shipments WHERE 1=1"
    params = []

    if facility and facility != "ALL":
        query += " AND origin_facility LIKE ?"
        params.append(f"%{facility}%")

    if risk_level and risk_level != "ALL":
        query += " AND risk_level = ?"
        params.append(risk_level)

    query += " ORDER BY order_value_usd DESC"
    cursor.execute(query, params)
    rows = cursor.fetchall()
    results = [dict(row) for row in rows]
    conn.close()
    return results

def resolve_gold_shipment(shipment_id, new_action="Đã điều hướng Air Priority"):
    """Kích hoạt điều phối khẩn cấp trên bảng Gold Delta"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    UPDATE gold_shipments
    SET action_status = ?, risk_level = 'ĐÃ XỬ LÝ'
    WHERE shipment_id = ?
    """, (new_action, shipment_id))
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print(f"Khoi tao SQLite scm_tracking.db thanh cong!")
    print(f"- So luong ban ghi Tracked: {len(get_all_shipments())}")
    print(f"- So luong ban ghi Gold Table: {len(get_gold_shipments())}")

"""
Samsung Global SCM - Late Delivery Risk Analytics Dashboard Backend
FastAPI Lightweight Application Server (Local Mini App)
Được phát triển theo tiêu chuẩn kỹ năng web-miniapp-developer:
- Backend: FastAPI, Pydantic, Uvicorn
- Database: SQLite kết nối qua database.py (WAL mode, Thread-Safe)
- Cung cấp RESTful APIs cho cả Tracked Shipments và Gold Delta Table
"""

import os
import io
import csv
import random
from typing import Optional
from fastapi import FastAPI, HTTPException, Query
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, Response
from pydantic import BaseModel
import database

# Khởi tạo CSDL SQLite nếu chưa có
database.init_db()

app = FastAPI(
    title="Samsung SCM Late Delivery Risk AI API",
    description="Backend API phục vụ Dashboard phân tích và dự báo rủi ro chuỗi cung ứng Samsung Electronics",
    version="2.0.0"
)

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

# Schema đầu vào dự báo
class ShipmentRequest(BaseModel):
    product: str
    facility: str
    destination: str
    mode: str
    carrier: str
    order_value: float = 50000.0
    congestion_index: float = 0.5
    iot_shock_alert: int = 0
    iot_temp_alert: int = 0

# Schema thêm đơn vào CSDL SQLite
class ShipmentCreate(BaseModel):
    tracking_code: Optional[str] = None
    product: str
    facility: str
    destination: str
    mode: str
    carrier: str
    order_value: float
    risk_score: float
    status: str
    recommendation: Optional[str] = ""

@app.get("/")
def read_root():
    """Phục vụ trực tiếp giao diện Dashboard"""
    index_path = os.path.join(CURRENT_DIR, "index.html")
    return FileResponse(index_path)

@app.get("/api/kpis")
def get_kpis():
    """Cung cấp các chỉ số tổng quan từ Databricks Lakehouse & CSDL Local"""
    shipments = database.get_all_shipments()
    gold_shipments = database.get_gold_shipments()
    high_risk_count = sum(1 for s in shipments if s.get("risk_score", 0) >= 65.0 and "ĐÃ XỬ LÝ" not in s.get("status", ""))
    resolved_count = sum(1 for s in shipments if "ĐÃ XỬ LÝ" in s.get("status", ""))
    gold_high_risk = sum(1 for g in gold_shipments if g.get("risk_score", 0) >= 65.0 and "ĐÃ XỬ LÝ" not in g.get("risk_level", ""))

    return {
        "dataset_volume": 500000,
        "features_count": 22,
        "avg_late_rate": 57.80,
        "model_accuracy": 80.68,
        "model_roc_auc": 0.8873,
        "model_f1_score": 0.8074,
        "train_rows": 400445,
        "test_rows": 99555,
        "local_tracked_count": len(shipments),
        "local_high_risk_count": high_risk_count,
        "local_resolved_count": resolved_count,
        "gold_total_count": len(gold_shipments),
        "gold_high_risk_count": gold_high_risk
    }

@app.post("/api/predict")
def predict_late_risk(shipment: ShipmentRequest):
    """
    Suy luận thời gian thực nguy cơ trễ hạn (Mô phỏng mô hình Random Forest Spark MLlib)
    """
    risk_score = 48.0

    # 1. Trọng số thị trường đích
    market_weights = {
        "North America": 18.0,
        "Western Europe": 12.0,
        "Australia & New Zealand": 6.0,
        "Middle East": 2.0,
        "East Asia": -6.0,
        "Southeast Asia": -12.0
    }
    risk_score += market_weights.get(shipment.destination, 0.0)

    # 2. Trọng số phương thức vận tải
    mode_weights = {
        "Ocean Container FCL": 10.0,
        "Air Standard (Consolidated)": 4.0,
        "Cross-Border High-Speed Trucking": 2.0,
        "Air Express (Direct Cargo)": -8.0
    }
    risk_score += mode_weights.get(shipment.mode, 0.0)

    # 3. Trọng số tắc nghẽn cảng Hub
    risk_score += (shipment.congestion_index - 0.5) * 24.0

    # 4. Trọng số cảm biến IoT
    if shipment.iot_shock_alert == 1 and shipment.iot_temp_alert == 1:
        risk_score += 38.0
    elif shipment.iot_shock_alert == 1:
        risk_score += 35.0
    elif shipment.iot_temp_alert == 1:
        risk_score += 3.0

    risk_score = min(98.8, max(8.5, risk_score))
    prediction_binary = 1 if risk_score >= 65.0 else 0

    recommendations = []
    if prediction_binary == 1:
        recommendations.append("Nâng hạng sang Air Express Direct Cargo khẩn cấp (Rút ngắn lead-time từ 28 ngày về 4 ngày)")
        recommendations.append("Gửi thông điệp API cảnh báo đại lý đối tác B2B trước 48h để điều hòa tồn kho và miễn trừ phạt SLA")
        if shipment.iot_shock_alert == 1:
            recommendations.append("Đưa kiện hàng vào luồng kiểm định an toàn pin lithium IATA khẩn cấp tại trạm trung chuyển")
        else:
            recommendations.append("Kích hoạt chuyển hướng qua kho đệm vệ tinh khu vực (Regional Buffer Hub)")
    else:
        recommendations.append("Duy trì lộ trình vận tải hiện tại (Luồng xanh an toàn tiêu chuẩn)")
        recommendations.append("Giám sát định kỳ qua hệ thống định vị RFID / GPS Cello")

    return {
        "shipment": shipment.dict(),
        "late_risk_probability": round(risk_score, 2),
        "prediction": prediction_binary,
        "status": "⚠️ DANGER_LATE_RISK" if prediction_binary == 1 else "✅ ON_TIME_SECURE",
        "recommendations": recommendations
    }

# ==========================================
# CSDL LOCAL SQLITE APIs: SỔ THEO DÕI VẬN ĐƠN
# ==========================================

@app.get("/api/shipments")
def list_shipments():
    """Lấy danh sách các vận đơn đang theo dõi trong SQLite"""
    return database.get_all_shipments()

@app.post("/api/shipments")
def create_shipment(data: ShipmentCreate):
    """Lưu một vận đơn mới vào SQLite"""
    tracking_code = data.tracking_code or f"SS-2026-{random.randint(10000, 99999)}"
    try:
        new_id = database.add_shipment(
            tracking_code=tracking_code,
            product=data.product,
            facility=data.facility,
            destination=data.destination,
            mode=data.mode,
            carrier=data.carrier,
            order_value=data.order_value,
            risk_score=data.risk_score,
            status=data.status,
            recommendation=data.recommendation or ""
        )
        return {"success": True, "id": new_id, "tracking_code": tracking_code}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/shipments/{shipment_id}/resolve")
def resolve_shipment_api(shipment_id: int):
    """Nút bấm 1-click giải cứu đơn: Nâng hạng Air Express & Kích hoạt SLA"""
    try:
        database.resolve_shipment(shipment_id, "Đã điều chuyển Air Express & Kích hoạt SLA")
        return {"success": True, "message": f"Đơn hàng #{shipment_id} đã được điều phối giải cứu thành công!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/api/shipments/{shipment_id}")
def delete_shipment_api(shipment_id: int):
    """Xóa một vận đơn khỏi CSDL theo dõi"""
    try:
        database.delete_shipment(shipment_id)
        return {"success": True, "message": f"Đã xóa đơn #{shipment_id} khỏi danh sách"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/export/csv")
def export_csv():
    """Xuất danh sách vận đơn ra file CSV để tải về máy"""
    shipments = database.get_all_shipments()
    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "ID", "Mã Vận Đơn", "Sản Phẩm", "Cơ Sở Xuất Xưởng",
        "Thị Trường Đến", "Phương Thức", "Hãng 3PL",
        "Giá Trị (USD)", "Xác Suất Trễ (%)", "Trạng Thái",
        "Khuyến Nghị", "Hành Động Đã Xử Lý", "Thời Gian Ghi Nhận"
    ])

    for s in shipments:
        writer.writerow([
            s.get("id"), s.get("tracking_code"), s.get("product"), s.get("facility"),
            s.get("destination"), s.get("mode"), s.get("carrier"),
            s.get("order_value"), s.get("risk_score"), s.get("status"),
            s.get("recommendation"), s.get("action_taken"), s.get("created_at")
        ])

    csv_bytes = output.getvalue().encode("utf-8-sig")
    return Response(
        content=csv_bytes,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=samsung_scm_late_risk_tracking.csv"}
    )

# ==========================================
# CSDL GOLD DELTA TABLE APIs (LAKEHOUSE)
# ==========================================

@app.get("/api/gold-shipments")
def list_gold_shipments(
    facility: Optional[str] = Query("ALL", description="Lọc theo cơ sở xuất xưởng"),
    risk: Optional[str] = Query("ALL", description="Lọc theo mức độ rủi ro")
):
    """Lấy danh sách các lô hàng giá trị cao trích xuất từ Gold Delta Table"""
    return database.get_gold_shipments(facility=facility, risk_level=risk)

@app.post("/api/gold-shipments/{shipment_id}/resolve")
def resolve_gold_api(shipment_id: str):
    """Kích hoạt điều phối khẩn cấp trên bảng Gold Delta"""
    try:
        database.resolve_gold_shipment(shipment_id, "Đã kích hoạt Air Priority & Báo SLA")
        return {"success": True, "message": f"Lô hàng {shipment_id} đã được điều phối khẩn cấp thành công!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/export/gold-csv")
def export_gold_csv():
    """Xuất danh sách Gold Delta Table ra file CSV"""
    gold = database.get_gold_shipments()
    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Mã Lô Hàng Gold", "Tên Sản Phẩm", "Danh Mục", "Cơ Sở Xuất Xưởng",
        "Thị Trường Đích", "Phương Thức", "Hãng 3PL", "Giá Trị (USD)",
        "Cự Ly (KM)", "SLA Cam Kết (Ngày)", "Chỉ Số Nghẽn Cảng",
        "IoT Va Đập", "IoT Nhiệt", "Xác Suất Trễ (%)", "Mức Độ Rủi Ro", "Trạng Thái Xử Lý"
    ])

    for g in gold:
        writer.writerow([
            g.get("shipment_id"), g.get("product_name"), g.get("category"), g.get("origin_facility"),
            g.get("destination_market"), g.get("shipping_mode"), g.get("carrier"), g.get("order_value_usd"),
            g.get("distance_km"), g.get("scheduled_days"), g.get("congestion_index"),
            g.get("iot_shock"), g.get("iot_temp"), g.get("risk_score"), g.get("risk_level"), g.get("action_status")
        ])

    csv_bytes = output.getvalue().encode("utf-8-sig")
    return Response(
        content=csv_bytes,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=samsung_gold_delta_high_value_shipments.csv"}
    )

# Mount static files
app.mount("/", StaticFiles(directory=CURRENT_DIR), name="static")

if __name__ == "__main__":
    import uvicorn
    print("==================================================================")
    print(" Samsung Global SCM - Late Delivery Analytics Dashboard Server")
    print(" Khoi dong may chu tai: http://127.0.0.1:8000")
    print("==================================================================")
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)

"""
Bộ sinh dữ liệu mô phỏng Chuỗi cung ứng Thiết bị điện tử giá trị cao (High-Value Electronics Supply Chain)
Đề tài đồ án cuối khóa Big Data: "Dự đoán rủi ro giao hàng trễ (Late Delivery Prediction)"
Quy mô: Tùy biến từ 100,000 đến 1,000,000 dòng CSV chuẩn PySpark / Databricks Delta Lake.
"""

import sys
import time
import numpy as np
import pandas as pd

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

def generate_electronics_supply_chain_dataset(num_records=500_000, output_csv="Samsung_Electronics_Supply_Chain_500K.csv"):
    print(f"[*] Bắt đầu sinh {num_records:,} bản ghi dữ liệu chuỗi cung ứng thiết bị điện tử...")
    start_time = time.time()
    np.random.seed(42)

    # 1. Danh mục sản phẩm điện tử giá trị cao (Samsung Ecosystem)
    products = [
        {"name": "Galaxy S26 Ultra 512GB", "category": "Flagship Smartphone", "base_price": 1299, "weight_kg": 0.35},
        {"name": "Galaxy Z Fold7 1TB", "category": "Foldable Smartphone", "base_price": 1899, "weight_kg": 0.40},
        {"name": "Galaxy Tab S10 Ultra 5G", "category": "High-end Tablet", "base_price": 1099, "weight_kg": 0.85},
        {"name": "Galaxy Book5 Pro 360", "category": "Premium Laptop", "base_price": 1599, "weight_kg": 1.60},
        {"name": "Neo QLED 8K Smart TV 75 inch", "category": "Consumer Display", "base_price": 2899, "weight_kg": 38.5},
        {"name": "Samsung 3nm Exynos SoC Wafer Box", "category": "Semiconductor Wafer", "base_price": 4500, "weight_kg": 4.2},
        {"name": "Enterprise NVMe SSD 16TB Server Module", "category": "Memory & Storage", "base_price": 1750, "weight_kg": 0.55},
        {"name": "Odyssey OLED G9 Gaming Monitor 49 inch", "category": "Consumer Display", "base_price": 1399, "weight_kg": 14.5}
    ]

    prod_indices = np.random.choice(len(products), size=num_records)
    prod_names = [products[i]["name"] for i in prod_indices]
    prod_categories = [products[i]["category"] for i in prod_indices]
    base_prices = np.array([products[i]["base_price"] for i in prod_indices], dtype=np.float32)
    base_weights = np.array([products[i]["weight_kg"] for i in prod_indices], dtype=np.float32)

    # Số lượng đặt hàng trong kiện hàng
    order_quantities = np.random.choice([1, 2, 5, 10, 20, 50, 100], size=num_records, p=[0.45, 0.25, 0.12, 0.08, 0.05, 0.03, 0.02])
    total_order_values = (base_prices * order_quantities * np.random.uniform(0.95, 1.05, size=num_records)).round(2)
    shipment_weights_kg = (base_weights * order_quantities * np.random.uniform(0.98, 1.05, size=num_records)).round(2)

    # 2. Cơ sở sản xuất & Hub xuất phát (Origins)
    origins = [
        "SEVT Thai Nguyen Complex (Vietnam)",
        "SEV Bac Ninh Complex (Vietnam)",
        "SEHC Ho Chi Minh High-Tech Park (Vietnam)",
        "Samsung Gumi Smart City (South Korea)",
        "Samsung Austin Semiconductor Hub (USA)"
    ]
    origin_choices = np.random.choice(origins, size=num_records, p=[0.40, 0.30, 0.15, 0.10, 0.05])

    # 3. Thị trường đích (Destinations)
    destinations = [
        "North America (US & Canada)",
        "Western Europe (Germany, France, UK)",
        "East Asia (Japan, Korea, Taiwan)",
        "Southeast Asia (Singapore, Thailand, Indo)",
        "Australia & New Zealand",
        "Middle East & Gulf Hub (Dubai)"
    ]
    destination_choices = np.random.choice(destinations, size=num_records, p=[0.32, 0.28, 0.15, 0.12, 0.07, 0.06])

    # 4. Phương thức vận chuyển & Đối tác Logistics
    shipping_modes = ["Air Express (Direct Cargo)", "Air Standard (Consolidated)", "Ocean Container FCL", "Cross-Border High-Speed Trucking"]
    shipping_mode_choices = np.random.choice(shipping_modes, size=num_records, p=[0.35, 0.40, 0.18, 0.07])

    carriers = ["Samsung SDS Cello", "DHL Global Forwarding", "FedEx Supply Chain", "UPS Supply Chain Solutions", "CJ Logistics Global"]
    carrier_choices = np.random.choice(carriers, size=num_records)

    # 5. Khoảng cách vận chuyển & Lịch trình cam kết (SLA Scheduled Days)
    dist_map = {
        "North America (US & Canada)": (11000, 15000),
        "Western Europe (Germany, France, UK)": (8500, 12000),
        "East Asia (Japan, Korea, Taiwan)": (2500, 4500),
        "Southeast Asia (Singapore, Thailand, Indo)": (800, 2500),
        "Australia & New Zealand": (6500, 9000),
        "Middle East & Gulf Hub (Dubai)": (5500, 7500)
    }

    distances = np.zeros(num_records, dtype=np.float32)
    scheduled_days = np.zeros(num_records, dtype=np.int32)

    for dest, (min_d, max_d) in dist_map.items():
        mask = (destination_choices == dest)
        count = np.sum(mask)
        if count > 0:
            distances[mask] = np.random.uniform(min_d, max_d, size=count)

    # Tính Scheduled Days theo Mode
    mode_mask_air_exp = (shipping_mode_choices == "Air Express (Direct Cargo)")
    mode_mask_air_std = (shipping_mode_choices == "Air Standard (Consolidated)")
    mode_mask_ocean = (shipping_mode_choices == "Ocean Container FCL")
    mode_mask_truck = (shipping_mode_choices == "Cross-Border High-Speed Trucking")

    scheduled_days[mode_mask_air_exp] = np.random.choice([2, 3, 4], size=np.sum(mode_mask_air_exp))
    scheduled_days[mode_mask_air_std] = np.random.choice([4, 5, 6, 7], size=np.sum(mode_mask_air_std))
    scheduled_days[mode_mask_ocean] = np.random.choice([18, 22, 28, 35], size=np.sum(mode_mask_ocean))
    scheduled_days[mode_mask_truck] = np.random.choice([3, 4, 5, 6], size=np.sum(mode_mask_truck))

    # 6. Các nhân tố rủi ro vận hành (Operational Risk Indicators)
    customs_hours = np.random.exponential(scale=8.0, size=num_records).round(1)
    hub_congestion_index = np.random.beta(a=2, b=5, size=num_records).round(3)  # [0, 1]
    weather_risk = np.random.choice(["Normal / Clear", "Adverse Weather Alert", "Extreme Typhoon / Blizzard"], size=num_records, p=[0.75, 0.20, 0.05])
    
    # Cảm biến IoT thông minh trên thùng hàng điện tử
    iot_shock_alert = np.random.choice([0, 1], size=num_records, p=[0.94, 0.06])
    iot_temp_alert = np.random.choice([0, 1], size=num_records, p=[0.97, 0.03])

    # 7. Tính toán Thực tế số ngày giao hàng (Actual Days) & Nhãn Rủi ro trễ hạn (Late Delivery Risk)
    delay_factors = (
        (customs_hours / 18.0) +
        (hub_congestion_index * 3.5) +
        (weather_risk == "Adverse Weather Alert") * 1.8 +
        (weather_risk == "Extreme Typhoon / Blizzard") * 4.5 +
        (iot_shock_alert == 1) * 2.2 +
        (distances / 10000.0) +
        np.random.normal(loc=0.0, scale=0.8, size=num_records)
    )

    actual_days = np.maximum(1, (scheduled_days + np.round(delay_factors) - 1.2)).astype(np.int32)
    late_delivery_risk = (actual_days > scheduled_days).astype(np.int32)
    delay_days = np.maximum(0, actual_days - scheduled_days)

    # 8. Mã vận đơn & Mã khách hàng
    shipment_ids = [f"SEC-LOG-{i+1:08d}" for i in range(num_records)]
    customer_ids = [f"B2B-CLIENT-{np.random.randint(1000, 9999)}" for _ in range(num_records)]

    # 9. Đóng gói DataFrame
    df = pd.DataFrame({
        "Shipment_ID": shipment_ids,
        "Customer_B2B_ID": customer_ids,
        "Product_Name": prod_names,
        "Product_Category": prod_categories,
        "Unit_Price_USD": base_prices,
        "Order_Quantity": order_quantities,
        "Total_Order_Value_USD": total_order_values,
        "Shipment_Weight_KG": shipment_weights_kg,
        "Origin_Facility": origin_choices,
        "Destination_Market": destination_choices,
        "Shipping_Mode": shipping_mode_choices,
        "Carrier_Partner": carrier_choices,
        "Distance_KM": distances.round(1),
        "Scheduled_Transit_Days": scheduled_days,
        "Actual_Transit_Days": actual_days,
        "Delay_Days": delay_days,
        "Customs_Clearance_Hours": customs_hours,
        "Hub_Congestion_Index": hub_congestion_index,
        "Weather_Condition": weather_risk,
        "IoT_Shock_Alert": iot_shock_alert,
        "IoT_Temp_Alert": iot_temp_alert,
        "Late_Delivery_Risk": late_delivery_risk  # TARGET VARIABLE (1: Late, 0: On-Time)
    })

    df.to_csv(output_csv, index=False, encoding="utf-8")
    elapsed = time.time() - start_time
    print(f"[OK] Đã xuất thành công file {output_csv}!")
    print(f"     - Số dòng: {len(df):,}")
    print(f"     - Số cột: {len(df.columns)}")
    print(f"     - Tỉ lệ giao hàng trễ (Late Rate): {df['Late_Delivery_Risk'].mean()*100:.2f}%")
    print(f"     - Thời gian tạo: {elapsed:.2f} giây")

if __name__ == "__main__":
    records = 500_000
    if len(sys.argv) > 1:
        try:
            records = int(sys.argv[1])
        except ValueError:
            pass
    out_file = f"Samsung_Electronics_Supply_Chain_{records//1000}K.csv"
    generate_electronics_supply_chain_dataset(num_records=records, output_csv=out_file)

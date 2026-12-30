"""
=============================================================================
BÀI THỰC HÀNH: THUẬT TOÁN HỒI QUY TUYẾN TÍNH (LINEAR REGRESSION)
Ứng dụng: Phân tích & Dự báo Doanh thu Bán lẻ theo Ngân sách Ads & Quy mô
Chương trình: Big Data Modeling & Machine Learning
File dữ liệu: data/thực hành hồi quy.csv
=============================================================================
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# ==========================================
# 1. ĐỌC DỮ LIỆU TỪ FILE CSV
# ==========================================
csv_path = "data/thực hành hồi quy.csv"
if not os.path.exists(csv_path):
    csv_path = "Chap07/Code/data/thực hành hồi quy.csv"

df = pd.read_csv(csv_path, encoding="utf-8-sig")

print("=== 5 DÒNG ĐẦU TIÊN CỦA BẢNG DỮ LIỆU CỬA HÀNG ===")
print(df.head())
print(f"\nTổng số cửa hàng quan sát: {len(df)}\n")

# ==========================================
# 2. HỒI QUY TUYẾN TÍNH ĐƠN BIẾN (OLS)
# ==========================================
X_single = df[['Ad_Budget_Triệu']]
y = df['Revenue_Triệu']

X_train, X_test, y_train, y_test = train_test_split(X_single, y, test_size=0.2, random_state=42)

model_simple = LinearRegression()
model_simple.fit(X_train, y_train)

beta_0 = model_simple.intercept_
beta_1 = model_simple.coef_[0]

print("=== KẾT QUẢ MÔ HÌNH HỒI QUY ĐƠN BIẾN ===")
print(f"Hệ số chặn (β₀ - Intercept) : {beta_0:.3f}")
print(f"Hệ số góc  (β₁ - Slope)     : {beta_1:.3f}")
print(f"Phương trình: Doanh Thu = {beta_0:.2f} + {beta_1:.2f} * Chi_Phí_Ads")

# Đánh giá trên tập Test
y_test_pred = model_simple.predict(X_test)
r2_simple = r2_score(y_test, y_test_pred)
mae_simple = mean_absolute_error(y_test, y_test_pred)
rmse_simple = np.sqrt(mean_squared_error(y_test, y_test_pred))

print(f"\nĐánh giá trên tập Test:")
print(f" - R²   : {r2_simple:.4f} (Giải thích được {r2_simple*100:.1f}% biến thiên)")
print(f" - MAE  : {mae_simple:.2f} triệu VNĐ")
print(f" - RMSE : {rmse_simple:.2f} triệu VNĐ\n")

# ==========================================
# 3. HỒI QUY TUYẾN TÍNH ĐA BIẾN
# ==========================================
X_multi = df[['Ad_Budget_Triệu', 'Store_Size_m2', 'Staff_Count']]
X_train_m, X_test_m, y_train_m, y_test_m = train_test_split(X_multi, y, test_size=0.2, random_state=42)

model_multi = LinearRegression()
model_multi.fit(X_train_m, y_train_m)

y_test_pred_m = model_multi.predict(X_test_m)
r2_multi = r2_score(y_test_m, y_test_pred_m)
mae_multi = mean_absolute_error(y_test_m, y_test_pred_m)

print("=== KẾT QUẢ MÔ HÌNH HỒI QUY ĐA BIẾN ===")
print(f"Hệ số chặn (β₀) : {model_multi.intercept_:.3f}")
for col, coef in zip(X_multi.columns, model_multi.coef_):
    print(f"Trọng số (β_{col}) : {coef:.3f}")

print(f"\nSo sánh hiệu năng:")
print(f" - Mô hình đơn biến (Chỉ dùng Ads)      : R² = {r2_simple:.4f} | MAE = {mae_simple:.2f} triệu")
print(f" - Mô hình đa biến  (Ads + Size + Staff): R² = {r2_multi:.4f} | MAE = {mae_multi:.2f} triệu\n")

# ==========================================
# 4. DỰ BÁO CHO ĐIỂM BÁN MỚI
# ==========================================
new_stores = pd.DataFrame({
    'Ad_Budget_Triệu': [25.0, 55.0],
    'Store_Size_m2': [50.0, 160.0],
    'Staff_Count': [3, 8]
}, index=['Cửa hàng A (Phố cổ)', 'Cửa hàng B (Ngoại ô)'])

predictions = model_multi.predict(new_stores)
new_stores['Doanh_Thu_Dự_Báo_Triệu'] = np.round(predictions, 1)

print("=== BẢNG DỰ BÁO DOANH THU CHO CÁC CHI NHÁNH MỚI ===")
print(new_stores)

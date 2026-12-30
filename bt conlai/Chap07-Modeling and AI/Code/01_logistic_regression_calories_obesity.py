"""
Thuật toán: Hồi quy Logistic (Logistic Regression) cho Phân loại Nhị phân
Bài toán: Dự đoán Tình trạng Béo phì dựa trên Năng lượng nạp vào cơ thể (Calories)
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    confusion_matrix, 
    classification_report, 
    accuracy_score, 
    precision_score, 
    recall_score, 
    f1_score,
    roc_auc_score
)

# 1. Đọc dữ liệu
data_path = os.path.join(os.path.dirname(__file__), 'data', 'calories_obesity.csv')
if not os.path.exists(data_path):
    # Nếu chạy từ thư mục gốc
    data_path = 'Chap07/Code/data/calories_obesity.csv'

df = pd.read_csv(data_path)
print("=== THÔNG TIN DỮ LIỆU ===")
print(df.head())
print("\nPhân phối nhãn (0: Bình thường, 1: Béo phì):")
print(df['obesity'].value_counts())

# 2. Tách biến độc lập X và biến phụ thuộc y
X = df[['daily_calories']]
y = df['obesity']

# Chia tập train/test theo tỷ lệ 80/20
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)

# 3. Huấn luyện mô hình Logistic Regression
model = LogisticRegression(solver='lbfgs', random_state=42)
model.fit(X_train, y_train)

# Trích xuất tham số
beta_0 = model.intercept_[0]
beta_1 = model.coef_[0][0]
odds_ratio_100kcal = np.exp(beta_1 * 100)
threshold_calories = -beta_0 / beta_1

print("\n=== THAM SỐ MÔ HÌNH ===")
print(f"Hệ số chặn (β0) : {beta_0:.5f}")
print(f"Hệ số góc  (β1) : {beta_1:.5f}")
print(f"Tỷ số chênh (Odds Ratio per 100 kcal): {odds_ratio_100kcal:.4f}")
print(f"Ngưỡng Calorie hòa vốn (P = 50%)    : {threshold_calories:.1f} kcal/ngày")

# 4. Đánh giá trên tập Test
y_pred_test = model.predict(X_test)
y_prob_test = model.predict_proba(X_test)[:, 1]

print("\n=== KẾT QUẢ ĐÁNH GIÁ TRÊN TẬP TEST ===")
print(f"Accuracy : {accuracy_score(y_test, y_pred_test)*100:.2f}%")
print(f"Precision: {precision_score(y_test, y_pred_test)*100:.2f}%")
print(f"Recall   : {recall_score(y_test, y_pred_test)*100:.2f}%")
print(f"F1-Score : {f1_score(y_test, y_pred_test):.4f}")
print(f"ROC-AUC  : {roc_auc_score(y_test, y_prob_test):.4f}")

print("\nBáo cáo phân loại chi tiết:")
print(classification_report(y_test, y_pred_test, target_names=['Không béo phì (0)', 'Béo phì (1)']))

# 5. Dự báo cho các trường hợp mới
new_patients = pd.DataFrame({
    'Hồ sơ': ['Người A (Ăn kiêng)', 'Người B (Tiêu chuẩn)', 'Người C (Cận ngưỡng)', 'Người D (Thừa calo)', 'Người E (Bội thực)'],
    'daily_calories': [1800, 2200, 2500, 2900, 3400]
})

probs = model.predict_proba(new_patients[['daily_calories']])[:, 1]
preds = model.predict(new_patients[['daily_calories']])

new_patients['Xác suất Béo phì'] = [f"{p*100:.2f}%" for p in probs]
new_patients['Dự báo'] = ['Béo phì (1)' if pred == 1 else 'Không béo phì (0)' for pred in preds]

print("\n=== DỰ BÁO CHO CÁ NHÂN MỚI ===")
print(new_patients.to_string(index=False))

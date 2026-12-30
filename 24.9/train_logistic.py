import sys
sys.stdout.reconfigure(encoding='utf-8')

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

# 1. Đọc dữ liệu
data_path = 'calories_obesity.csv'
df = pd.read_csv(data_path)

print("="*60)
print("1. TỔNG QUAN DỮ LIỆU:")
print(f"- Tổng số mẫu dữ liệu: {len(df)}")
counts = df['obesity'].value_counts()
print(f"- Phân bố nhãn:")
print(f"  + 0 (Bình thường): {counts.get(0, 0)} mẫu ({counts.get(0, 0)/len(df)*100:.1f}%)")
print(f"  + 1 (Béo phì)    : {counts.get(1, 0)} mẫu ({counts.get(1, 0)/len(df)*100:.1f}%)")
print(f"- Lượng calo trung bình: {df['daily_calories'].mean():.1f} kcal/ngày")
print(f"- Lượng calo nhỏ nhất  : {df['daily_calories'].min():.1f} kcal/ngày")
print(f"- Lượng calo lớn nhất  : {df['daily_calories'].max():.1f} kcal/ngày")
print("="*60)

# 2. Chuẩn bị X và y
X = df[['daily_calories']]
y = df['obesity']

# 3. Chia tập Train/Test (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Huấn luyện Logistic Regression
model = LogisticRegression()
model.fit(X_train, y_train)

# 5. Đánh giá mô hình trên tập Test
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

print("2. KẾT QUẢ HUẤN LUYỆN & ĐÁNH GIÁ (TRÊN TẬP TEST - 41 MẪU):")
print(f"- Độ chính xác (Accuracy): {acc * 100:.2f}%")
print("\n- Ma trận nhầm lẫn (Confusion Matrix):")
print(f"  + Đúng là Bình thường (True Negative):  {cm[0, 0]}")
print(f"  + Đoán nhầm Béo phì   (False Positive): {cm[0, 1]}")
print(f"  + Bỏ sót Béo phì      (False Negative): {cm[1, 0]}")
print(f"  + Đúng là Béo phì     (True Positive):  {cm[1, 1]}")

print("\n- Báo cáo phân loại chi tiết:")
print(classification_report(y_test, y_pred, target_names=['Bình thường (0)', 'Béo phì (1)']))

# 6. Phương trình Logistic: P(y=1) = 1 / (1 + e^-(w*X + b))
w = model.coef_[0][0]
b = model.intercept_[0]
threshold_calories = -b / w

print("="*60)
print("3. PHƯƠNG TRÌNH & THÔNG SỐ TOÁN HỌC:")
print(f"- Trọng số w (Slope): {w:.5f}")
print(f"- Hệ số chệch b (Intercept): {b:.5f}")
print(f"=> Ngưỡng calo tương ứng xác suất 50%: {threshold_calories:.1f} kcal/ngày")
print(f"   (Dưới {threshold_calories:.1f} kcal dự báo Bình thường, trên {threshold_calories:.1f} kcal dự báo Béo phì)")

# 7. Thử nghiệm dự báo cho vài mức calo cụ thể
print("="*60)
print("4. DỰ ĐOÁN XÁC SUẤT TRÊN CÁC MỨC CALO CỤ THỂ:")
test_samples = [1800, 2200, 2480, 2520, 2800, 3200]
for cal in test_samples:
    sample_df = pd.DataFrame([[cal]], columns=['daily_calories'])
    prob = model.predict_proba(sample_df)[0][1]
    pred = model.predict(sample_df)[0]
    label = "BÉO PHÌ (1)" if pred == 1 else "BÌNH THƯỜNG (0)"
    print(f"  * Calo = {cal:4d} kcal -> Xác suất béo phì: {prob*100:6.2f}% => Dự báo: {label}")

# 8. Vẽ biểu đồ trực quan hóa đường cong Sigmoid
plt.figure(figsize=(10, 6))

# Vẽ các điểm thực tế
plt.scatter(df['daily_calories'], df['obesity'], c=df['obesity'], cmap='bwr', alpha=0.6, edgecolors='k', label='Dữ liệu thực tế')

# Vẽ đường cong hàm Sigmoid
cal_range = np.linspace(df['daily_calories'].min() - 100, df['daily_calories'].max() + 100, 300)
cal_range_df = pd.DataFrame(cal_range, columns=['daily_calories'])
prob_curve = model.predict_proba(cal_range_df)[:, 1]

plt.plot(cal_range, prob_curve, color='green', linewidth=2.5, label='Đường cong Logistic (Sigmoid)')

# Vẽ đường ngưỡng 50%
plt.axhline(0.5, color='gray', linestyle='--', alpha=0.7, label='Ngưỡng xác suất 0.5 (50%)')
plt.axvline(threshold_calories, color='orange', linestyle='--', linewidth=2, label=f'Ngưỡng calo ({threshold_calories:.1f} kcal)')

plt.title('Hồi Quy Logistic: Dự Đoán Nguy Cơ Béo Phì Dựa Trên Calo Hàng Ngày', fontsize=13, fontweight='bold')
plt.xlabel('Lượng Calo Hàng Ngày (daily_calories)', fontsize=11)
plt.ylabel('Xác Suất Béo Phì (Probability)', fontsize=11)
plt.yticks([0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0])
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc='center left')
plt.tight_layout()

output_plot = 'logistic_regression_plot.png'
plt.savefig(output_plot, dpi=300)
print("="*60)
print(f"Đã lưu biểu đồ trực quan vào file: {output_plot}")

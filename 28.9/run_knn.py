import sys
import os

# Fix Unicode output encoding for Windows PowerShell / CMD
if sys.platform.startswith("win"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 1. Cấu hình giao diện biểu đồ
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (8, 5)

# Thư mục lưu biểu đồ
output_dir = "plots"
os.makedirs(output_dir, exist_ok=True)

# 2. Tải dữ liệu Iris
print("="*60)
print("1. TẢI VÀ KHÁM PHÁ DỮ LIỆU IRIS")
print("="*60)
iris = load_iris()
df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
df['target'] = iris.target
df['species'] = df['target'].map({0: 'Setosa', 1: 'Versicolor', 2: 'Virginica'})

print("\n--- 5 DÒNG ĐẦU TIÊN CỦA BỘ DỮ LIỆU ---")
print(df.head())

print("\n--- THỐNG KÊ MÔ TẢ (DESCRIBE) ---")
print(df.describe())

# Trực quan hóa tương quan Pairplot
g = sns.pairplot(df.drop('target', axis=1), hue='species', palette='Dark2', markers=["o", "s", "D"])
g.fig.suptitle("Phân bố đặc trưng giữa các loài hoa Iris", y=1.02)
pairplot_path = os.path.join(output_dir, "iris_pairplot.png")
plt.savefig(pairplot_path, dpi=300, bbox_inches='tight')
plt.close()
print(f"\n[+] Đã lưu biểu đồ Pairplot tại: {pairplot_path}")

# 3. Tiền xử lý dữ liệu
print("\n" + "="*60)
print("2. TIỀN XỬ LÝ DỮ LIỆU (CHIA TẬP VÀ CHUẨN HÓA)")
print("="*60)
X = df[iris.feature_names]
y = df['target']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"Kích thước tập Train (80%): {X_train.shape[0]} mẫu")
print(f"Kích thước tập Test  (20%): {X_test.shape[0]} mẫu")

# Chuẩn hóa StandardScaler
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("\n3 mẫu đầu tiên của tập Train sau chuẩn hóa Z-score:")
print(np.round(X_train_scaled[:3], 3))

# 4. Huấn luyện mô hình KNN (K = 5)
print("\n" + "="*60)
print("3. HUẤN LUYỆN MÔ HÌNH KNN (K = 5)")
print("="*60)
knn = KNeighborsClassifier(n_neighbors=5, metric='minkowski', p=2)
knn.fit(X_train_scaled, y_train)
y_pred = knn.predict(X_test_scaled)
print("Mô hình KNN (K=5) đã được huấn luyện thành công!")

# 5. Đánh giá hiệu năng mô hình
print("\n" + "="*60)
print("4. ĐÁNH GIÁ HIỆU NĂNG MÔ HÌNH")
print("="*60)
acc = accuracy_score(y_test, y_pred)
print(f"Độ chính xác (Accuracy) trên tập Test: {acc * 100:.2f}%\n")

print("--- BÁO CÁO PHÂN LOẠI CHI TIẾT (CLASSIFICATION REPORT) ---")
print(classification_report(y_test, y_pred, target_names=iris.target_names))

cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(6, 5))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=iris.target_names,
            yticklabels=iris.target_names)
plt.title("Ma Trận Nhầm Lẫn (Confusion Matrix) - KNN (K=5)", fontsize=13, fontweight='bold')
plt.xlabel("Nhãn Dự Đoán (Predicted)", fontsize=11)
plt.ylabel("Nhãn Thực Tế (Actual)", fontsize=11)
plt.tight_layout()
cm_path = os.path.join(output_dir, "confusion_matrix.png")
plt.savefig(cm_path, dpi=300)
plt.close()
print(f"[+] Đã lưu biểu đồ Ma trận nhầm lẫn tại: {cm_path}")

# 6. Tìm giá trị K tối ưu
print("\n" + "="*60)
print("5. TÌM GIÁ TRỊ K TỐI ƯU (HYPERPARAMETER TUNING)")
print("="*60)
error_rates = []
k_range = range(1, 26)

for k in k_range:
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train_scaled, y_train)
    pred_k = model.predict(X_test_scaled)
    error_rates.append(np.mean(pred_k != y_test))

plt.figure(figsize=(9, 5))
plt.plot(k_range, error_rates, color='darkorange', linestyle='--', marker='o', markerfacecolor='blue', markersize=8)
plt.title('Tỷ lệ lỗi (Error Rate) theo giá trị K', fontsize=14, fontweight='bold')
plt.xlabel('Giá trị K', fontsize=12)
plt.ylabel('Tỷ lệ lỗi (Error Rate)', fontsize=12)
plt.xticks(k_range)
plt.grid(True)
plt.tight_layout()
k_path = os.path.join(output_dir, "k_error_rate.png")
plt.savefig(k_path, dpi=300)
plt.close()
print(f"[+] Đã lưu biểu đồ tỷ lệ lỗi theo K tại: {k_path}")

best_k = k_range[np.argmin(error_rates)]
min_error = min(error_rates)
print(f"-> Giá trị K tối ưu (tỷ lệ lỗi thấp nhất): K = {best_k} (Tỷ lệ lỗi = {min_error:.4f}, Độ chính xác = {(1 - min_error)*100:.2f}%)")

# 7. Dự báo cho mẫu hoa mới
print("\n" + "="*60)
print("6. DỰ BÁO CHO MẪU HOA MỚI (INFERENCE)")
print("="*60)
sample_new = np.array([[5.2, 3.6, 1.4, 0.2]])
sample_new_scaled = scaler.transform(sample_new)

predicted_label = knn.predict(sample_new_scaled)[0]
predicted_proba = knn.predict_proba(sample_new_scaled)[0]
species_name = iris.target_names[predicted_label]

print(f"Thông số đầu vào (cm):")
for feat, val in zip(iris.feature_names, sample_new[0]):
    print(f"  - {feat}: {val} cm")

print(f"\n=> KẾT QUẢ DỰ BÁO: LOÀI HOA '{species_name.upper()}'")
print("\nXác suất dự báo chi tiết cho từng loài:")
for name, prob in zip(iris.target_names, predicted_proba):
    print(f"  - {name:12s}: {prob * 100:.1f}%")
print("="*60)

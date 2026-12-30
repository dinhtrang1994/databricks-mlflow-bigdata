"""
Thuật toán 4: K-Nearest Neighbors (K láng giềng gần nhất - KNN)
Ứng dụng: Phân loại nhóm rủi ro khách hàng dựa trên độ tương đồng hành vi
"""

import numpy as np

# 1. Hàm tính khoảng cách Euclidean giữa 2 điểm
def euclidean_distance(x1, x2):
    return np.sqrt(np.sum((x1 - x2) ** 2))

# 2. Thuật toán KNN
def knn_predict(X_train, y_train, x_query, k=3):
    # Bước 1: Tính khoảng cách từ điểm truy vấn đến tất cả các điểm trong tập huấn luyện
    distances = [euclidean_distance(x_query, x) for x in X_train]
    
    # Bước 2: Sắp xếp và lấy chỉ số của K điểm gần nhất
    k_indices = np.argsort(distances)[:k]
    
    # Bước 3: Lấy nhãn của K điểm láng giềng
    k_nearest_labels = y_train[k_indices]
    
    # Bước 4: Biểu quyết đa số (Majority Voting)
    counts = np.bincount(k_nearest_labels)
    prediction = np.argmax(counts)
    confidence = counts[prediction] / k
    
    return prediction, confidence, k_indices, [distances[i] for i in k_indices]

# 3. Dữ liệu khách hàng chuẩn hóa: [Chi tiêu mua sắm (0-1), Số lượt truy cập (0-1)]
# Nhãn y: 1 = Khách hàng VIP, 0 = Khách hàng Phổ thông
X_train = np.array([
    [0.9, 0.85],  # Khách 1
    [0.85, 0.90], # Khách 2
    [0.80, 0.75], # Khách 3
    [0.2, 0.3],   # Khách 4
    [0.15, 0.25], # Khách 5
    [0.25, 0.20], # Khách 6
    [0.30, 0.40]  # Khách 7
])
y_train = np.array([1, 1, 1, 0, 0, 0, 0])

# Khách hàng mới cần phân loại
x_new = np.array([0.78, 0.82])
K = 3

pred, conf, nearest_idx, nearest_dists = knn_predict(X_train, y_train, x_new, k=K)

print(f"=== THUẬT TOÁN K-NEAREST NEIGHBORS (K={K}) ===")
print(f"Điểm khách hàng mới: {x_new}")
print("\nTop 3 láng giềng gần nhất:")
for idx, d in zip(nearest_idx, nearest_dists):
    lbl = "VIP" if y_train[idx] == 1 else "Phổ thông"
    print(f"- Khách hàng #{idx+1}: Tọa độ {X_train[idx]}, Khoảng cách = {d:.4f}, Nhãn = {lbl}")

final_label = "KHÁCH HÀNG VIP (Ưu đãi đặc quyền)" if pred == 1 else "KHÁCH HÀNG PHỔ THÔNG"
print(f"\n=> Kết luận phân loại: {final_label} (Độ tin cậy: {conf*100:.1f}%)")

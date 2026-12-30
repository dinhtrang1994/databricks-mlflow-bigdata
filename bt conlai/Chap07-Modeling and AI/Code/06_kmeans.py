"""
Thuật toán 6: Phân cụm K-Means (K-Means Clustering)
Ứng dụng: Phân khúc khách hàng không nhãn dựa trên hành vi mua sắm
"""

import numpy as np

# 1. Thuật toán K-Means từ đầu
class KMeansClustering:
    def __init__(self, k=3, max_iters=100, random_state=42):
        self.k = k
        self.max_iters = max_iters
        self.random_state = random_state
        self.centroids = None

    def fit(self, X):
        np.random.seed(self.random_state)
        n_samples, n_features = X.shape
        
        # Bước 1: Khởi tạo ngẫu nhiên K trọng tâm cụm ban đầu (Centroids)
        random_indices = np.random.choice(n_samples, size=self.k, replace=False)
        self.centroids = X[random_indices].copy()
        
        print(f"=== BẮT ĐẦU PHÂN CỤM K-MEANS (K={self.k}) ===")
        print(f"Khởi tạo K={self.k} trọng tâm ban đầu:\n{self.centroids.round(2)}")
        
        for iteration in range(self.max_iters):
            # Bước 2: Gán mỗi điểm dữ liệu vào trọng tâm gần nhất (Euclidean distance)
            # Tính khoảng cách từ mỗi điểm đến K trọng tâm
            distances = np.linalg.norm(X[:, np.newaxis] - self.centroids, axis=2)
            cluster_labels = np.argmin(distances, axis=1)
            
            # Bước 3: Cập nhật lại tọa độ trọng tâm bằng trung bình cộng các điểm trong cụm
            new_centroids = np.array([
                X[cluster_labels == c].mean(axis=0) if np.sum(cluster_labels == c) > 0 else self.centroids[c]
                for c in range(self.k)
            ])
            
            # Bước 4: Kiểm tra điều kiện hội tụ (Vị trí trọng tâm không đổi)
            shift = np.sum(np.abs(new_centroids - self.centroids))
            if shift < 1e-6:
                print(f"Thuật toán K-Means đã hội tụ tại vòng lặp thứ {iteration + 1}!")
                break
            self.centroids = new_centroids
            
        # Tính tổng bình phương sai số trong cụm (WSSSE)
        min_dists = np.min(distances, axis=1)
        self.wssse = np.sum(min_dists ** 2)
        return cluster_labels

# 2. Dữ liệu RFM chuẩn hóa của 8 khách hàng: [Recency (ngày gần nhất), Monetary (triệu đồng)]
X_customers = np.array([
    [5, 50],   # Mới mua, Tiền cao -> Cụm VIP
    [8, 45],   # Mới mua, Tiền cao -> Cụm VIP
    [10, 40],  # Mới mua, Tiền cao -> Cụm VIP
    [120, 5],  # Lâu chưa mua, Tiền thấp -> Cụm Ngủ quên
    [150, 4],  # Lâu chưa mua, Tiền thấp -> Cụm Ngủ quên
    [180, 2],  # Lâu chưa mua, Tiền thấp -> Cụm Ngủ quên
    [15, 15],  # Mới mua, Tiền vừa -> Cụm Tiềm năng
    [20, 18]   # Mới mua, Tiền vừa -> Cụm Tiềm năng
], dtype=float)

kmeans = KMeansClustering(k=3, max_iters=50)
labels = kmeans.fit(X_customers)

print("\n=== KẾT QUẢ PHÂN CỤM & TỌA ĐỘ TRỌNG TÂM CUỐI CÙNG ===")
for c_id, center in enumerate(kmeans.centroids):
    print(f"Cụm {c_id}: Tọa độ trọng tâm = [Recency: {center[0]:.1f} ngày, Monetary: {center[1]:.1f} triệu VNĐ]")
print(f"Tổng sai số bình phương cụm (WSSSE): {kmeans.wssse:.2f}")

print("\n=== PHÂN BỔ KHÁCH HÀNG ===")
for i, (pt, lbl) in enumerate(zip(X_customers, labels)):
    print(f"Khách hàng #{i+1} ({pt[0]:.0f} ngày, {pt[1]:.0f} tr) -> Gán vào Cụm {lbl}")

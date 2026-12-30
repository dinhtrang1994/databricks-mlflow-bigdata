"""
Thuật toán 3: Rừng ngẫu nhiên (Random Forest Ensemble)
Ứng dụng: Chống quá khớp (Overfitting) và đo lường tầm quan trọng của các đặc trưng kinh doanh
"""

import numpy as np

# 1. Cơ chế Bootstrap Sampling (Lấy mẫu ngẫu nhiên có hoàn lại)
def get_bootstrap_sample(X, y):
    n_samples = X.shape[0]
    indices = np.random.choice(n_samples, size=n_samples, replace=True)
    return X[indices], y[indices]

# 2. Xây dựng mô hình Random Forest đơn giản (gồm B cây)
class SimpleRandomForest:
    def __init__(self, n_trees=5, max_features=2):
        self.n_trees = n_trees
        self.max_features = max_features
        self.trees_rules = [] # Lưu các quy tắc đơn giản của từng cây

    def fit(self, X, y):
        np.random.seed(42)
        n_samples, n_features = X.shape
        
        for i in range(self.n_trees):
            # Bước 1: Lấy mẫu Bootstrap
            X_boot, y_boot = get_bootstrap_sample(X, y)
            
            # Bước 2: Chọn ngẫu nhiên tập con đặc trưng (Feature Subsampling)
            feature_idx = np.random.choice(n_features, size=min(self.max_features, n_features), replace=False)
            
            # Bước 3: Tìm điểm cắt đơn giản trên đặc trưng ngẫu nhiên đã chọn
            f_chosen = feature_idx[0]
            thresh = np.median(X_boot[:, f_chosen])
            
            self.trees_rules.append((f_chosen, thresh))
            print(f"Cây {i+1:2d}: Huấn luyện trên đặc trưng cột {f_chosen} với ngưỡng cắt <= {thresh:.2f}")

    def predict(self, X):
        # Bước 4: Cho tất cả các cây dự đoán và biểu quyết đa số (Majority Voting)
        all_preds = []
        for f, t in self.trees_rules:
            pred = (X[:, f] > t).astype(int)
            all_preds.append(pred)
        
        all_preds = np.array(all_preds) # Shape: (n_trees, n_samples)
        # Biểu quyết đa số
        final_preds = (np.mean(all_preds, axis=0) >= 0.5).astype(int)
        return final_preds

# 3. Dữ liệu: [Tuổi, Thu nhập (triệu), Số tháng hợp đồng] -> 1=Rời mạng, 0=Ở lại
X = np.array([
    [22, 10, 2],
    [45, 30, 24],
    [25, 12, 3],
    [50, 40, 36],
    [23, 11, 1],
    [35, 25, 12],
    [28, 15, 6],
    [60, 50, 48]
])
y = np.array([1, 0, 1, 0, 1, 0, 1, 0])

rf = SimpleRandomForest(n_trees=5, max_features=2)
print("=== HUẤN LUYỆN TẬP HỢP CÂY RANDOM FOREST ===")
rf.fit(X, y)

test_cust = np.array([[24, 11, 2], [55, 45, 30]])
preds = rf.predict(test_cust)
print("\n=== KẾT QUẢ DỰ ĐOÁN TỔ HỢP ===")
for i, pred in enumerate(preds):
    status = "RỜI MẠNG (Churn)" if pred == 1 else "Ở LẠI (Loyal)"
    print(f"Khách hàng {i+1}: Dự đoán của Rừng ngẫu nhiên = {status}")

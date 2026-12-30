"""
Thuật toán 5: Support Vector Machines (SVM - Máy véc-tơ hỗ trợ)
Ứng dụng: Tìm siêu phẳng phân tách (Hyperplane) tối ưu có lề an toàn (Margin) lớn nhất
"""

import numpy as np

# 1. Huấn luyện Linear SVM bằng Gradient Descent với hàm mất mát Hinge Loss
# Hàm mục tiêu: Min (1/2 * ||w||^2 + C * sum(max(0, 1 - y_i * (w.x_i + b))))
class LinearSVM:
    def __init__(self, learning_rate=0.001, lambda_param=0.01, n_iters=1000):
        self.lr = learning_rate
        self.lambda_param = lambda_param
        self.n_iters = n_iters
        self.w = None
        self.b = None

    def fit(self, X, y):
        # SVM yêu cầu nhãn y thuộc {-1, +1}
        y_ = np.where(y <= 0, -1, 1)
        n_samples, n_features = X.shape
        self.w = np.zeros(n_features)
        self.b = 0.0

        for _ in range(self.n_iters):
            for idx, x_i in enumerate(X):
                # Kiểm tra điều kiện: y_i * (w . x_i + b) >= 1
                condition = y_[idx] * (np.dot(x_i, self.w) + self.b) >= 1
                if condition:
                    # Điểm nằm ngoài Margin: chỉ cập nhật điều chuẩn độ dài w
                    self.w -= self.lr * (2 * self.lambda_param * self.w)
                else:
                    # Điểm vi phạm Margin (Support Vector): phạt sai số
                    self.w -= self.lr * (2 * self.lambda_param * self.w - np.dot(x_i, y_[idx]))
                    self.b -= self.lr * (-y_[idx])

    def predict(self, X):
        linear_output = np.dot(X, self.w) + self.b
        return np.sign(linear_output)

# 2. Dữ liệu bài toán: [Số dư tài khoản (triệu), Số năm quan hệ khách hàng] -> 1: Cho vay, 0: Từ chối
X = np.array([
    [100.0, 5.0],
    [80.0,  4.0],
    [120.0, 6.0],
    [20.0,  1.0],
    [15.0,  0.5],
    [30.0,  2.0]
])
y = np.array([1, 1, 1, 0, 0, 0])

svm = LinearSVM(learning_rate=0.01, lambda_param=0.05, n_iters=1000)
svm.fit(X, y)

print("=== HUẤN LUYỆN SUPPORT VECTOR MACHINES (LINEAR SVM) ===")
print(f"Vector trọng số tối ưu (w): {svm.w.round(4)}")
print(f"Hệ số dịch chuyển (b): {svm.b:.4f}")
margin_width = 2.0 / np.linalg.norm(svm.w)
print(f"Độ rộng lề an toàn tối đa (Margin = 2/||w||): {margin_width:.4f}")

# Dự báo khách hàng mới
x_test = np.array([[90.0, 4.5], [25.0, 1.0]])
preds = svm.predict(x_test)
print("\n=== KẾT QUẢ DỰ BÁO RANH GIỚI AN TOÀN ===")
for i, p in enumerate(preds):
    status = "ĐỦ ĐIỀU KIỆN VAY (Phía an toàn)" if p > 0 else "TỪ CHỐI (Vùng rủi ro)"
    print(f"Hồ sơ {i+1} {x_test[i]}: Quyết định = {status}")

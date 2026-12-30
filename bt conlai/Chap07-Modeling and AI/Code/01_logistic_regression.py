"""
Thuật toán 1: Hồi quy Logistic (Logistic Regression) cho Phân loại Nhị phân
Ứng dụng: Chấm điểm rủi ro hồ sơ tín dụng / Phát hiện giao dịch gian lận
"""

import numpy as np

# 1. Khởi tạo dữ liệu mẫu (X: [Thu nhập (triệu/tháng), Tỷ lệ nợ/thu nhập (%)], y: 1=Nợ xấu, 0=Tốt)
X = np.array([
    [10.0, 0.45],
    [12.0, 0.50],
    [15.0, 0.30],
    [25.0, 0.20],
    [30.0, 0.15],
    [8.0,  0.60],
    [9.5,  0.55],
    [40.0, 0.10],
    [18.0, 0.25],
    [7.0,  0.70]
])
y = np.array([1, 1, 0, 0, 0, 1, 1, 0, 0, 1])

# 2. Hàm kích hoạt Sigmoid: biến đổi giá trị thực z thành xác suất trong khoảng (0, 1)
def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))

# 3. Huấn luyện mô hình bằng thuật toán Tối ưu hóa Gradient Descent
np.random.seed(42)
num_samples, num_features = X.shape
weights = np.zeros(num_features)
bias = 0.0
learning_rate = 0.01
epochs = 1000

print("=== BẮT ĐẦU HUẤN LUYỆN LOGISTIC REGRESSION ===")
for epoch in range(epochs):
    # Bước 1: Tính tổ hợp tuyến tính z = w1*x1 + w2*x2 + b
    z = np.dot(X, weights) + bias
    
    # Bước 2: Tính xác suất dự báo qua hàm Sigmoid
    y_pred = sigmoid(z)
    
    # Bước 3: Tính đạo hàm hàm mất mát (Log Loss / Binary Cross-Entropy)
    dw = (1 / num_samples) * np.dot(X.T, (y_pred - y))
    db = (1 / num_samples) * np.sum(y_pred - y)
    
    # Bước 4: Cập nhật tham số theo hướng ngược gradient
    weights -= learning_rate * dw
    bias -= learning_rate * db
    
    if (epoch + 1) % 200 == 0:
        loss = - (1 / num_samples) * np.sum(y * np.log(y_pred + 1e-9) + (1 - y) * np.log(1 - y_pred + 1e-9))
        print(f"Epoch {epoch+1:4d}/{epochs} | Log Loss: {loss:.4f} | Weights: {weights.round(3)} | Bias: {bias:.3f}")

# 4. Dự báo cho khách hàng mới (Thu nhập 11 triệu, Tỷ lệ nợ 0.40)
new_customer = np.array([11.0, 0.40])
prob_default = sigmoid(np.dot(new_customer, weights) + bias)
decision = "TỪ CHỐI CHO VAY (Nợ xấu)" if prob_default >= 0.5 else "DUYỆT CHO VAY (An toàn)"

print("\n=== KẾT QUẢ THẨM ĐỊNH KHÁCH HÀNG MỚI ===")
print(f"Hồ sơ: Thu nhập = 11 triệu/tháng, Tỷ lệ nợ = 40%")
print(f"Xác suất nợ xấu P(Default): {prob_default * 100:.2f}%")
print(f"Quyết định của hệ thống: {decision}")

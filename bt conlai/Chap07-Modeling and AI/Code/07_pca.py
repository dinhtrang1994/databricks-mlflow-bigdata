"""
Thuật toán 7: Phân tích thành phần chính (Principal Component Analysis - PCA)
Ứng dụng: Giảm chiều dữ liệu từ nhiều biến hành vi thành 2-3 trục chỉ số tổng hợp
"""

import numpy as np

# 1. Thuật toán PCA từng bước từ Đại số tuyến tính
def run_pca(X, n_components=2):
    # Bước 1: Chuẩn hóa dữ liệu về trung bình 0 (Zero-centering)
    mean_vec = np.mean(X, axis=0)
    X_centered = X - mean_vec
    
    # Bước 2: Tính ma trận hiệp phương sai (Covariance Matrix)
    # Sigma = (1 / (N - 1)) * (X_centered.T @ X_centered)
    cov_matrix = np.cov(X_centered, rowvar=False)
    
    # Bước 3: Phân rã Trị riêng (Eigenvalues) và Vector riêng (Eigenvectors)
    eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)
    
    # Bước 4: Sắp xếp theo thứ tự trị riêng giảm dần
    sorted_indices = np.argsort(eigenvalues)[::-1]
    sorted_eigenvalues = eigenvalues[sorted_indices]
    sorted_eigenvectors = eigenvectors[:, sorted_indices]
    
    # Bước 5: Chọn k vector riêng đầu tiên làm ma trận chuyển đổi W
    projection_matrix = sorted_eigenvectors[:, :n_components]
    
    # Bước 6: Chiếu dữ liệu ban đầu lên không gian mới: Z = X_centered @ W
    X_pca = np.dot(X_centered, projection_matrix)
    
    # Tính tỷ lệ phương sai giải thích được (Explained Variance Ratio)
    total_variance = np.sum(sorted_eigenvalues)
    explained_variance_ratio = sorted_eigenvalues[:n_components] / total_variance
    
    return X_pca, explained_variance_ratio, projection_matrix

# 2. Dữ liệu: 6 khách hàng với 4 biến hành vi
# [Thời gian lướt web (phút), Số trang xem, Số lượt nhấp chuột, Giá trị giỏ hàng ($)]
X_raw = np.array([
    [45.0, 15.0, 80.0, 150.0],
    [50.0, 18.0, 95.0, 180.0],
    [10.0,  3.0, 12.0,  20.0],
    [12.0,  4.0, 15.0,  25.0],
    [30.0, 10.0, 50.0,  90.0],
    [35.0, 11.0, 55.0, 110.0]
])

X_reduced, var_ratio, W = run_pca(X_raw, n_components=2)

print("=== THUẬT TOÁN GIẢM CHIỀU DỮ LIỆU PCA ===")
print(f"Kích thước ma trận gốc ban đầu: {X_raw.shape} (4 chiều)")
print(f"Kích thước ma trận sau khi nén PCA: {X_reduced.shape} (2 chiều)")

print("\n=== TỶ LỆ PHƯƠNG SAI GIẢI THÍCH (EXPLAINED VARIANCE) ===")
print(f"Trục chính 1 (PC1): {var_ratio[0]*100:.2f}% thông tin")
print(f"Trục chính 2 (PC2): {var_ratio[1]*100:.2f}% thông tin")
print(f"Tổng lượng thông tin giữ lại sau khi nén: {np.sum(var_ratio)*100:.2f}%")

print("\n=== TỌA ĐỘ DỮ LIỆU NÉN 2D ĐỂ VẼ BIỂU ĐỒ ===")
for i, pt in enumerate(X_reduced):
    print(f"Khách hàng #{i+1}: PC1 = {pt[0]:7.2f}, PC2 = {pt[1]:7.2f}")

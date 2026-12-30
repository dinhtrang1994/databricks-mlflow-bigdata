"""
Thuật toán 2: Cây quyết định (Decision Tree Classifier)
Quy trình thực hiện chuẩn 6 bước:
1. Bước 1: Bắt đầu tại nút gốc chứa toàn bộ tập dữ liệu, tính Gini_gốc.
2. Bước 2: Duyệt qua tất cả cột đặc trưng f và ngưỡng t để tìm điểm cắt tiềm năng.
3. Bước 3: Tính Gini Gain, chọn (f*, t*) mang lại Gini Gain lớn nhất để phân nhánh.
4. Bước 4: Đệ quy phân nhánh cho từng nút con.
5. Bước 5: Kiểm tra điều kiện dừng (Gini = 0, chạm max_depth, hoặc số mẫu quá nhỏ).
6. Bước 6: Gán nhãn cho nút lá theo tỷ lệ đa số.
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier, plot_tree, export_text
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# ==============================================================================
# PHẦN 1: VÍ DỤ TRÊN BỘ DỮ LIỆU ĐẶC TRƯNG ĐỊNH TÍNH (CATEGORICAL FEATURES)
# ==============================================================================
print("=================================================================")
print("PHẦN 1: CÂY QUYẾT ĐỊNH TRÊN ĐẶC TRƯNG ĐỊNH TÍNH (XÉT DUYỆT THẺ)")
print("=================================================================")

# 1. Khởi tạo dữ liệu định tính
data_cat = {
    "Lich_su_tin_dung": ["Tot", "Tot", "Binh_thuong", "Xau", "Xau", "Tot", "Binh_thuong", "Binh_thuong"],
    "Thu_nhap": ["Cao", "Trung_binh", "Cao", "Thap", "Trung_binh", "Thap", "Trung_binh", "Thap"],
    "Duyet_vay": ["Co", "Co", "Co", "Khong", "Khong", "Co", "Khong", "Khong"]
}
df_cat = pd.DataFrame(data_cat)
print("\n1. Bảng dữ liệu định tính ban đầu:")
print(df_cat)

# 2. Tiền xử lý: Mã hóa One-Hot
X_cat_raw = df_cat[["Lich_su_tin_dung", "Thu_nhap"]]
y_cat = df_cat["Duyet_vay"]
X_cat_encoded = pd.get_dummies(X_cat_raw, drop_first=False, dtype=int)
print("\n2. Dữ liệu sau khi mã hóa One-Hot:")
print(X_cat_encoded)

# 3. Huấn luyện mô hình (Thực hiện tự động 6 bước)
model_cat = DecisionTreeClassifier(criterion="gini", max_depth=3, random_state=42)
model_cat.fit(X_cat_encoded, y_cat)

# 4. Hiển thị quy tắc phân nhánh dạng văn bản
print("\n3. Quy tắc phân nhánh dạng văn bản:")
print(export_text(model_cat, feature_names=X_cat_encoded.columns.tolist()))

# 5. Dự đoán hồ sơ mới (Bước 6: Gán nhãn lá)
new_customer_cat = pd.DataFrame([{
    "Lich_su_tin_dung_Binh_thuong": 0,
    "Lich_su_tin_dung_Tot": 1,
    "Lich_su_tin_dung_Xau": 0,
    "Thu_nhap_Cao": 0,
    "Thu_nhap_Thap": 0,
    "Thu_nhap_Trung_binh": 1
}])
pred_cat = model_cat.predict(new_customer_cat)
print(f"4. Dự đoán khách hàng mới (Lịch sử: Tot, Thu nhập: Trung_binh) -> Kết quả: {pred_cat[0]}")


# ==============================================================================
# PHẦN 2: VÍ DỤ TRÊN BỘ DỮ LIỆU ĐẶC TRƯNG ĐỊNH LƯỢNG (NUMERICAL FEATURES)
# ==============================================================================
print("\n=================================================================")
print("PHẦN 2: CÂY QUYẾT ĐỊNH TRÊN ĐẶC TRƯNG ĐỊNH LƯỢNG (XÉT DUYỆT TÍN DỤNG)")
print("=================================================================")

# 1. Khởi tạo dữ liệu định lượng
data_num = {
    "Thu_nhap_trieu": [10, 15, 20, 8, 25, 12, 30, 7],
    "Diem_CIC": [450, 600, 720, 400, 780, 580, 800, 350],
    "Duyet_vay": [0, 1, 1, 0, 1, 0, 1, 0]  # 1: Duyệt, 0: Từ chối
}
df_num = pd.DataFrame(data_num)
print("\n1. Bảng dữ liệu định lượng mẫu:")
print(df_num)

# 2. Minh họa thuật toán tìm điểm cắt tối ưu (f*, t*) bằng Python thuần
def calculate_gini(y):
    if len(y) == 0:
        return 0.0
    p1 = np.sum(y == 1) / len(y)
    p0 = 1.0 - p1
    return 1.0 - (p0**2 + p1**2)

X_arr = df_num[["Thu_nhap_trieu", "Diem_CIC"]].values
y_arr = df_num["Duyet_vay"].values
feature_names_num = ["Thu nhập (triệu)", "Điểm CIC"]

# Bước 1: Tính Gini gốc
gini_goc = calculate_gini(y_arr)
print(f"\n2. Bước 1 — Gini gốc tại nút cha: {gini_goc:.4f}")

# Bước 2 & 3: Tìm f* và t* mang lại Gini Gain lớn nhất
best_gain = -1.0
best_f = None
best_t = None
n_samples, n_features = X_arr.shape

for f in range(n_features):
    thresholds = np.unique(X_arr[:, f])
    for t in thresholds:
        left_mask = X_arr[:, f] <= t
        right_mask = ~left_mask
        
        if np.sum(left_mask) == 0 or np.sum(right_mask) == 0:
            continue
            
        n_left, n_right = np.sum(left_mask), np.sum(right_mask)
        gini_left = calculate_gini(y_arr[left_mask])
        gini_right = calculate_gini(y_arr[right_mask])
        gini_split = (n_left / n_samples) * gini_left + (n_right / n_samples) * gini_right
        
        gain = gini_goc - gini_split
        if gain > best_gain:
            best_gain = gain
            best_f = f
            best_t = t

print(f"   Bước 2 & 3 — Đặc trưng phân nhánh tốt nhất (f*): {feature_names_num[best_f]}")
print(f"   Bước 2 & 3 — Ngưỡng cắt tối ưu (t*): <= {best_t}")
print(f"   Bước 2 & 3 — Mức tăng độ tinh khiết (Gini Gain lớn nhất): {best_gain:.4f}")

# 3. Huấn luyện toàn bộ cây quyết định với Scikit-Learn
model_num = DecisionTreeClassifier(criterion="gini", max_depth=2, random_state=42)
model_num.fit(df_num[["Thu_nhap_trieu", "Diem_CIC"]], df_num["Duyet_vay"])

print("\n3. Quy tắc phân nhánh dạng văn bản:")
print(export_text(model_num, feature_names=feature_names_num))

# 4. Dự đoán khách hàng mới (Bước 6)
new_customers_num = pd.DataFrame([
    {"Thu_nhap_trieu": 22, "Diem_CIC": 650},
    {"Thu_nhap_trieu": 9, "Diem_CIC": 420}
])
predictions = model_num.predict(new_customers_num)

print("\n4. Kết quả dự đoán cho khách hàng mới:")
for idx, pred in enumerate(predictions):
    kh_name = f"Khách hàng {chr(65 + idx)}"
    ket_qua = "DUYỆT CHO VAY" if pred == 1 else "TỪ CHỐI DUYỆT VAY"
    thu_nhap = new_customers_num.loc[idx, "Thu_nhap_trieu"]
    cic = new_customers_num.loc[idx, "Diem_CIC"]
    print(f"   - {kh_name} (Thu nhập: {thu_nhap}tr, CIC: {cic}) -> {ket_qua}")


# ==============================================================================
# PHẦN 3: VÍ DỤ THỰC TẾ VỚI 3 BIẾN ĐỊNH LƯỢNG & 1 TARGET ĐỊNH TÍNH (FILE CSV)
# ==============================================================================
print("\n=================================================================")
print("PHẦN 3: CÂY QUYẾT ĐỊNH VỚI 3 BIẾN ĐỊNH LƯỢNG & 1 TARGET ĐỊNH TÍNH TỪ DATA/CREDIT_APPROVAL.CSV")
print("=================================================================")

# 1. Đọc dữ liệu mô phỏng từ thư mục data
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "data", "credit_approval.csv")
df_credit = pd.read_csv(csv_path)

print(f"\n1. Đọc thành công tệp dữ liệu: {csv_path}")
print(f"   - Kích thước dữ liệu: {df_credit.shape[0]} dòng, {df_credit.shape[1]} cột")
print("\n5 dòng đầu tiên:")
print(df_credit.head())

print("\nThống kê mô tả 3 biến định lượng:")
print(df_credit[["Thu_nhap_trieu", "Diem_CIC", "So_du_tiet_kiem_trieu"]].describe())

print("\nPhân phối biến mục tiêu định tính (Duyet_vay):")
print(df_credit["Duyet_vay"].value_counts())

# 2. Phân tách đặc trưng X và nhãn y
features_3 = ["Thu_nhap_trieu", "Diem_CIC", "So_du_tiet_kiem_trieu"]
X_3 = df_credit[features_3]
y_3 = df_credit["Duyet_vay"]

# 3. Chia tập Train (80%) và Test (20%)
X_train, X_test, y_train, y_test = train_test_split(
    X_3, y_3, test_size=0.2, random_state=42, stratify=y_3
)
print(f"\n2. Kích thước tập huấn luyện (Train): {X_train.shape[0]} mẫu")
print(f"   Kích thước tập kiểm thử (Test):     {X_test.shape[0]} mẫu")

# 4. Huấn luyện mô hình Cây quyết định
model_credit = DecisionTreeClassifier(criterion="gini", max_depth=3, random_state=42)
model_credit.fit(X_train, y_train)
print("\n3. Huấn luyện mô hình Cây quyết định 3 đặc trưng hoàn tất!")

# 5. Đánh giá tầm quan trọng của 3 đặc trưng (Feature Importances)
print("\n4. Tầm quan trọng của các đặc trưng (Feature Importance):")
for feat_name, imp_val in zip(features_3, model_credit.feature_importances_):
    print(f"   - {feat_name:25s}: {imp_val * 100:6.2f}%")

# 6. Hiển thị quy tắc phân nhánh dạng văn bản
print("\n5. Quy tắc phân nhánh cây quyết định (Tree Rules):")
print(export_text(model_credit, feature_names=features_3))

# 7. Đánh giá hiệu năng trên tập kiểm thử (Test Set)
y_pred_credit = model_credit.predict(X_test)
acc_credit = accuracy_score(y_test, y_pred_credit)
print(f"6. Đánh giá trên tập kiểm thử (Test Set):")
print(f"   - Độ chính xác tổng thể (Accuracy): {acc_credit * 100:.2f}%")
print("\n   - Ma trận nhầm lẫn (Confusion Matrix):")
print(confusion_matrix(y_test, y_pred_credit, labels=["Duyet", "Tu_choi"]))
print("\n   - Báo cáo phân loại chi tiết (Classification Report):")
print(classification_report(y_test, y_pred_credit))

# 8. Dự đoán và tính xác suất cho 3 khách hàng mới
new_applicants = pd.DataFrame([
    {"Thu_nhap_trieu": 35.0, "Diem_CIC": 750, "So_du_tiet_kiem_trieu": 40.0},  # Khách hàng A: Điểm cao, thu nhập cao
    {"Thu_nhap_trieu": 15.0, "Diem_CIC": 480, "So_du_tiet_kiem_trieu": 20.0},  # Khách hàng B: Điểm thấp, thu nhập thấp, ít tiết kiệm
    {"Thu_nhap_trieu": 22.0, "Diem_CIC": 620, "So_du_tiet_kiem_trieu": 85.0},  # Khách hàng C: Điểm trung bình nhưng tiết kiệm tốt
])

app_predictions = model_credit.predict(new_applicants)
app_probabilities = model_credit.predict_proba(new_applicants)

print("7. Kết quả dự đoán và xác suất cho hồ sơ khách hàng mới:")
for idx, (pred, proba) in enumerate(zip(app_predictions, app_probabilities)):
    kh_tag = f"Khách hàng {chr(65 + idx)}"
    app_inc = new_applicants.loc[idx, "Thu_nhap_trieu"]
    app_cic = new_applicants.loc[idx, "Diem_CIC"]
    app_sav = new_applicants.loc[idx, "So_du_tiet_kiem_trieu"]
    
    # Xác định xác suất duyệt
    duyet_idx = list(model_credit.classes_).index("Duyet")
    prob_duyet = proba[duyet_idx] * 100
    ket_luan = "ĐỒNG Ý DUYỆT VAY" if pred == "Duyet" else "TỪ CHỐI DUYỆT VAY"
    
    print(f"   - {kh_tag} (Thu nhập: {app_inc}tr, CIC: {app_cic}, Tiết kiệm: {app_sav}tr)")
    print(f"     -> Kết luận: {ket_luan} (Xác suất duyệt: {prob_duyet:.1f}%)\n")

# 🍷 BẢN MÔ TẢ & THIẾT KẾ SƠ BỘ GIAO DIỆN (UI/UX MOCKUP)
## HỆ THỐNG MLOPS DASHBOARD & DỰ BÁO CHẤT LƯỢNG RƯỢU VANG (DATABRICKS & MLFLOW)

---

## 📌 1. TỔNG QUAN KIẾN TRÚC & PHONG CÁCH THIẾT KẾ (DESIGN SYSTEM)

### 1.1. Bảng màu chủ đạo (Color Palette - Wine Analytics Luxury Theme)
- **Primary Color (Burgundy / Vang Đỏ):** `#722F37` (Màu nhận diện đặc trưng của rượu vang đỏ).
- **Secondary / Deep Canvas (Nền tối sang trọng):** `#0F172A` (Slate Dark Navy 900) kết hợp `#1E293B` (Slate Dark Navy 800 cho Thẻ Cards).
- **Accent Emerald (Chỉ số xuất sắc / Model Champion):** `#10B981` (Xanh ngọc chuẩn xác, tạo điểm nhấn chất lượng cao).
- **Accent Amber (Cảnh báo / Borderline):** `#F59E0B` (Vàng hổ phách).
- **Accent Cyan / Sky (Chỉ số tracking MLOps):** `#06B6D4` / `#38BDF8`.
- **Text & Contrast:** Chữ trắng sáng `#F8FAFC`, chữ phụ `#94A3B8`, độ tương phản đạt chuẩn WCAG AAA.
- **Phong cách:** Glassmorphism bán trong suốt, đổ bóng mềm mại (Soft Elevation Blur), góc bo hiện đại `border-radius: 12px`.

### 1.2. Sơ đồ luồng giao diện tổng thể (Mermaid Architecture)

```mermaid
graph TD
    App[🖥️ Ứng Dụng MLOps Wine Quality Dashboard] --> Header[Header: Tiêu đề + Trạng thái MLflow + Nút Đổi Theme Sáng/Tối]
    App --> MainNav[Thanh Điều Hướng Tabs Phân Hệ]
    
    MainNav --> Tab1[📊 Tab 1: Tổng Quan & Bảng Xếp Hạng Leaderboard]
    MainNav --> Tab2[🍷 Tab 2: Trình Thử Nghiệm Dự Báo Rượu Trực Tuyến]
    MainNav --> Tab3[📈 Tab 3: Thư Viện Biểu Đồ & Artifacts Nghiên Cứu]
    MainNav --> Tab4[🎯 Tab 4: Lời Giải 5 Câu Hỏi Thực Hành Mở Rộng]
    MainNav --> Tab5[🔍 Tab 5: Khám Phá Dữ Liệu & MLflow Database]
    MainNav --> Tab6[📄 Tab 6: Báo Cáo & Xuất Dữ Liệu]
    
    Tab1 --> KPI[4 Thẻ KPI: Model Champion, 94.38% Acc, 76.92% F1, 74 Runs]
    Tab1 --> Table[Bảng Đối Chứng 6 Mô Hình Baseline vs Tuned vs Ensembles]
    Tab1 --> Chart[Đồ Thị Cột So Sánh Đa Chỉ Số Accuracy/Precision/Recall/F1]
    
    Tab2 --> FormInput[11 Thanh Trượt & Ô Nhập Chỉ Số Hóa Lý Rượu]
    Tab2 --> Presets[3 Nút Chọn Nhanh: Rượu Thượng Hạng / Phổ Thông / Ranh Giới]
    Tab2 --> ResultBox[Hộp Kết Quả: Phân Loại 🍷 + Đồng Hồ Xác Suất + Giải Thích]
    
    Tab3 --> ImgViewer[Trình Xem & Phóng To Heatmap, Confusion Matrix, ROC-AUC]
    Tab4 --> Accordion[5 Khối Phân Tích Lời Giải Chuyên Sâu Kèm Mã Minh Họa]
    Tab5 --> TableData[Bảng Tìm Kiếm & Lọc 1599 Dòng Dữ Liệu Rượu Vang]
    Tab5 --> MlflowBtn[Nút 1-Click Khởi Động Giao Diện Gốc MLflow UI:5000]
```

---

## 🖥️ 2. BỐ CỤC KHUNG DÂY (ASCII WIREFRAME MOCKUP)

Dưới đây là hình ảnh khung dây mô phỏng chi tiết giao diện khi hiển thị trên màn hình máy tính của bạn:

```text
+==================================================================================================+
|  🍷 WINE QUALITY MLOPS DASHBOARD | Databricks & MLflow Production                [🌙 Dark] [🔔] |
|  Mô hình phân loại & tối ưu siêu tham số chất lượng rượu vang đỏ                                 |
+==================================================================================================+
| [📊 Leaderboard]  [🍷 Bộ Thử Nghiệm Dự Báo]  [📈 Biểu Đồ Artifacts]  [🎯 5 Câu Hỏi]  [🔍 Dữ Liệu] |
+==================================================================================================+
|                                                                                                  |
| ┌────────────────┐ ┌────────────────┐ ┌────────────────┐ ┌────────────────┐ ┌─────────────────┐ |
| │ MODEL CHAMPION │ │ ACCURACY BEST  │ │ F1-SCORE BEST  │ │ RECALL CAO NHẤT│ │ TỔNG SỐ RUNS   │ |
| │ RF (Expanded)  │ │    94.38 %     │ │    76.92 %     │ │ 79.07% (LightG)│ │ 74 Runs Đã Log │ |
| │ Alias: @champion││ (+5.32% vs Base)││ (+13.76% vs DT)│ │ Bắt 8/10 rượu ngon│ Trạng thái: Sẵn sàng│
| └────────────────┘ └────────────────┘ └────────────────┘ └────────────────┘ └─────────────────┘ |
|                                                                                                  |
| ┌─ 📊 BẢNG XẾP HẠNG & SO SÁNH 6 MÔ HÌNH THỰC NGHIỆM ───────────────────────────────────────────┐ |
| │ STT │ Thuật Toán & Phương Pháp       │ Accuracy │ F1-Score │ Precision│ Recall   │ Trạng Thái│ |
| │ ─── │ ────────────────────────────── │ ──────── │ ──────── │ ──────── │ ──────── │ ──────────│ |
| │ 01  │ Random Forest (Expanded+Weight)│  94.38%  │  76.92%  │  85.71%  │  69.77%  │ 👑 CHAMPION│ |
| │ 02  │ LightGBM Classifier            │  92.19%  │  73.12%  │  68.00%  │  79.07%  │ ⚡ TOP RECALL│
| │ 03  │ Decision Tree (Hyperopt Tuned) │  92.50%  │  72.09%  │  72.09%  │  72.09%  │ ✨ CANDIDATE│ |
| │ 04  │ XGBoost Classifier             │  91.88%  │  70.45%  │  68.89%  │  72.09%  │ ⚡ ENSEMBLE │ |
| │ 05  │ Random Forest (Baseline)       │  93.44%  │  70.42%  │  89.29%  │  58.14%  │ 📦 BASELINE │ |
| │ 06  │ Decision Tree (Baseline)       │  89.06%  │  63.16%  │  57.69%  │  69.77%  │ 📦 BASELINE │ |
| └──────────────────────────────────────────────────────────────────────────────────────────────┘ |
|                                                                                                  |
| ┌─ 📉 TRỰC QUAN HÓA SO SÁNH CHỈ SỐ METRICS ────────────────────────────────────────────────────┐ |
| │  Accuracy  ████████████████████████████████████████████ 94.38% (Random Forest Tuned)         │ |
| │  F1-Score  ████████████████████████████████ 76.92% (Random Forest Tuned)                     │ |
| │  Precision ██████████████████████████████████████ 85.71%                                     │ |
| │  Recall    ██████████████████████████████████ 79.07% (LightGBM)                              │ |
| └──────────────────────────────────────────────────────────────────────────────────────────────┘ |
+==================================================================================================+
```

---

## 🍷 3. CHI TIẾT TỪNG PHÂN HỆ MÀN HÌNH

### 3.1. Phân hệ 1: Bộ Thử Nghiệm Dự Báo Rượu Tương Tác (Wine Tester)
Màn hình này cho phép bạn hoặc giảng viên trực tiếp nhập các chỉ số kiểm nghiệm thực tế hoặc chọn mẫu nhanh để mô hình AI đưa ra phán đoán:

```text
+--------------------------------------------------------------------------------------------------+
| 🍷 BỘ THỬ NGHIỆM DỰ BÁO CHẤT LƯỢNG RƯỢU VANG THỜI GIAN THỰC (CHAMPION MODEL INFERENCE)            |
+--------------------------------------------------------------------------------------------------+
| [⚡ Chọn nhanh mẫu thử]:  (🌟 Mẫu Rượu Thượng Hạng)  (🍾 Mẫu Rượu Phổ Thông)  (⚖️ Mẫu Ranh Giới)   |
|--------------------------------------------------------------------------------------------------|
| CÁC CHỈ SỐ HÓA LÝ (INPUT FEATURES):                     │ KẾT QUẢ DỰ BÁO (AI PREDICTION):        |
|                                                         │                                        |
| 1. Nồng độ cồn (Alcohol %):     [ 11.5 % ] ────o─────   │ ┌────────────────────────────────────┐ |
| 2. Axit bay hơi (Volatile Ac.): [ 0.32   ] ──o───────   │ │   🍷 RƯỢU THƯỢNG HẠNG (XUẤT SẮC)   │ |
| 3. Axit cố định (Fixed Acid.):  [ 8.5    ] ──────o───   │ │       Đạt Chuẩn Quality >= 7       │ |
| 4. Axit Citric:                 [ 0.45   ] ───o──────   │ └────────────────────────────────────┘ |
| 5. Đường dư (Residual Sugar):   [ 2.2    ] ─o────────   │                                        |
| 6. Muối Clorua (Chlorides):     [ 0.065  ] ──o───────   │ Xác suất dự đoán (Confidence):         |
| 7. SO2 Tự do (Free SO2):        [ 18.0   ] ────o─────   │ [████████████████████░░░░] 87.5%       │
| 8. Tổng SO2 (Total SO2):        [ 48.0   ] ──────o───   │                                        |
| 9. Tỷ trọng (Density):          [ 0.9958 ] ────o─────   │ 💡 Đánh giá yếu tố ảnh hưởng:          |
| 10. Độ pH:                      [ 3.32   ] ─────o────   │ • Nồng độ cồn (11.5%) cao vượt trội.   │
| 11. Sunfat (Sulphates):         [ 0.78   ] ──────o───   │ • Độ bay hơi axit thấp (vị êm dịu).    │
|                                                         │ • Tỷ lệ SO2 tự do cân bằng hoàn hảo.   │
| [ 🚀 DỰ BÁO NGAY ]      [ 🔄 ĐẶT LẠI MẶC ĐỊNH ]         │ Mô hình sử dụng: @champion (Version 1) │
+--------------------------------------------------------------------------------------------------+
```

---

### 3.2. Phân hệ 2: Thư Viện Biểu Đồ & Artifacts Nghiên Cứu
Hiển thị toàn bộ các đồ thị trực quan hóa chất lượng cao được lưu tự động từ pipeline:

```text
+--------------------------------------------------------------------------------------------------+
| 📈 THƯ VIỆN ĐỒ THỊ & ARTIFACTS ĐÃ ĐĂNG KÝ VÀO MLFLOW                                             |
+--------------------------------------------------------------------------------------------------+
| [🖼️ Ma Trận Tương Quan (Heatmap)]  [🔲 Ma Trận Nhầm Lẫn (Confusion)]  [📉 Đường Cong ROC-AUC]    |
|--------------------------------------------------------------------------------------------------|
|                                                                                                  |
|   ┌──────────────────────────────────────────────┐  ┌────────────────────────────────────────┐   |
|   │ 🔲 CONFUSION MATRIX (TEST SET = 320 MẪU)     │  │ 📉 ROC-AUC CURVE (AUC = 0.902)         │   |
|   │                                              │  │                                        │   |
|   │             Dự báo: 0         Dự báo: 1      │  │  1.0 ┼               .---'''''''''     │   |
|   │  Thực tế 0: [  272 (TN)  ]   [   5 (FP)   ]  │  │  0.8 ┼          .---'                 │   |
|   │  Thực tế 1: [   13 (FN)  ]   [  30 (TP)   ]  │  │  0.6 ┼       .-'                      │   |
|   │                                              │  │  0.4 ┼    .-'                          │   |
|   │  • Độ chính xác phát hiện rượu thường: 98.2% │  │  0.2 ┼ .-'                             │   |
|   │  • Precision khi phán đoán rượu ngon:  85.7% │  │  0.0 ┼─────────────────────────────    │   |
|   │  • Bắt trúng 30/43 mẫu rượu ngon thực tế     │  │      0.0   0.2   0.4   0.6   0.8   1.0   │   |
|   └──────────────────────────────────────────────┘  └────────────────────────────────────────┘   |
|                                                                                                  |
| [🔍 Nhấp vào từng biểu đồ để phóng to toàn màn hình hoặc tải file PNG gốc về máy tính]          |
+--------------------------------------------------------------------------------------------------+
```

---

### 3.3. Phân hệ 3: Lời Giải 5 Câu Hỏi Mở Rộng (Lab Extension Q&A)
Trình bày dạng thẻ Accordion tương tác, nhấp vào thẻ nào sẽ mở bung nội dung phân tích chi tiết và đoạn code giải pháp:

```text
+--------------------------------------------------------------------------------------------------+
| 🎯 CHI TIẾT LỜI GIẢI 5 CÂU HỎI THỰC HÀNH MỞ RỘNG (DATABRICKS ASSIGNMENT EXTENSIONS)              |
+--------------------------------------------------------------------------------------------------+
| [▼] CÂU 1: Mở rộng Search Space Hyperopt & Xử lý Dữ liệu Mất Cân Bằng (Class Imbalance)  [ĐÃ GIẢI] |
|     • Vấn đề: Chỉ 13.57% mẫu là rượu ngon (>=7), dẫn đến mô hình Baseline bị thiên vị nhãn 0.     |
|     • Giải pháp: Tích hợp class_weight='balanced', tăng n_estimators (50-300), max_depth (5-30).  |
|     • Hiệu quả: F1-score tăng vọt từ 70.42% -> 76.92%, Recall tăng mạnh từ 58.14% -> 69.77%.     |
|--------------------------------------------------------------------------------------------------|
| [▶] CÂU 2: Kỹ Nghệ Đặc Trưng (Feature Engineering với 5 Biến Hóa Học Mới)               [ĐÃ GIẢI] |
|--------------------------------------------------------------------------------------------------|
| [▶] CÂU 3: So Sánh Thuật Toán Hiện Đại (XGBoost vs LightGBM)                            [ĐÃ GIẢI] |
|--------------------------------------------------------------------------------------------------|
| [▶] CÂU 4: Cơ Chế Tự Động Ghi Nhận Artifacts (Images, Metrics) Vào MLflow Run           [ĐÃ GIẢI] |
|--------------------------------------------------------------------------------------------------|
| [▶] CÂU 5: Quản Trị Vòng Đời & Model Aliasing (@champion & @challenger)                 [ĐÃ GIẢI] |
+--------------------------------------------------------------------------------------------------+
```

---

### 3.4. Phân hệ 4: Khám Phá Dữ Liệu & Kết Nối MLflow Database
Cung cấp bảng tra cứu nhanh tập dữ liệu rượu vang và các nút tiện ích mở báo cáo:

```text
+--------------------------------------------------------------------------------------------------+
| 🔍 TRA CỨU DỮ LIỆU WINE QUALITY & TIỆN ÍCH HỆ THỐNG                                              |
+--------------------------------------------------------------------------------------------------+
| [🔍 Tìm kiếm...]   [Lọc: Tất cả chất lượng ▼]   [Sắp xếp: Nồng độ cồn giảm dần ▼]   [Xuất CSV]   |
|--------------------------------------------------------------------------------------------------|
| ID   │ Fixed Acid │ Volatile │ Citric │ Sugar │ pH   │ Alcohol │ Quality │ Phân Loại AI            |
| ───  │ ────────── │ ──────── │ ────── │ ───── │ ──── │ ─────── │ ─────── │ ─────────────────────── |
| #001 │ 8.5        │ 0.28     │ 0.56   │ 1.8   │ 3.30 │ 10.5%   │ 7       │ 🍷 Thượng Hạng (>= 7)   |
| #002 │ 7.4        │ 0.70     │ 0.00   │ 1.9   │ 3.51 │ 9.4%    │ 5       │ 🍾 Phổ Thông (< 7)      |
| ...  │ (Hiển thị 10 dòng trên mỗi trang / Tổng số 1,599 dòng dữ liệu)                            |
|--------------------------------------------------------------------------------------------------|
| ⚡ KHỐI PHÍM TẮT HỆ THỐNG:                                                                      |
| [ 🚀 Khởi Động MLflow Native UI (Cổng 5000) ]  -> Mở giao diện gốc SQLite mlflow.db               |
| [ 📄 Mở Báo Cáo Hoàn Chỉnh (Word .docx) ]       -> Mở Bao_Cao_Thuc_Hanh_MLflow.docx               |
| [ 📓 Mở Jupyter Notebook (.ipynb) ]            -> Mở MLflow_Wine_Quality_Tutorial.ipynb          |
+--------------------------------------------------------------------------------------------------+
```

---

## 🛠️ 4. KIẾN TRÚC KỸ THUẬT & CÁCH THỨC VẬN HÀNH

| Thành Phần | Công Nghệ Lựa Chọn | Vai Trò & Lợi Thế |
| :--- | :--- | :--- |
| **Giao diện (Frontend)** | HTML5 + CSS3 Flexbox/Grid + JS Thuần | Siêu nhẹ, hiển thị nhanh như chớp, không cần cài đặt Node.js/React phức tạp. |
| **Thư viện đồ thị** | Chart.js (CDN tích hợp sẵn) | Vẽ đồ thị tương tác động (hover xem số liệu, chuyển đổi cột). |
| **Máy chủ (Backend API)** | Python FastAPI / Uvicorn (hoặc HTTP Server) | Xử lý API `/predict` gọi trực tiếp mô hình Champion trong `mlflow.db` chỉ trong vài mili-giây. |
| **Tiện ích Khởi Chạy** | File Batch `start_dashboard.bat` | Nhấp đúp chuột là tự động khởi động server và mở trình duyệt Google Chrome/Edge ngay lập tức. |

---

## 🌟 5. ĐIỂM NHẤN NỔI BẬT DÀNH CHO BẠN
1. **Trực quan sinh động:** Không chỉ là các con số khô khan, bạn có thể tự mình kéo thanh trượt nồng độ cồn, axit để xem mô hình AI phán đoán rượu ra sao.
2. **Chuẩn MLOps Doanh Nghiệp:** Thể hiện rõ mô hình nào là Champion (`@champion`), mô hình nào là Challenger (`@challenger`) đúng chuẩn quy trình Databricks & MLflow.
3. **Trọn gói cho báo cáo/thuyết trình:** Mở dashboard lên là có thể chiếu cho thầy cô/bạn bè xem ngay kết quả trực quan từ A-Z.

# 🍷 KẾ HOẠCH GIAO DIỆN TỐI GIẢN (MINIMAL PREDICTION FORM)
## BỘ CÔNG CỤ NHẬP LIỆU & DỰ BÁO CHẤT LƯỢNG RƯỢU VANG TRỰC TUYẾN

---

## 🎯 1. MỤC TIÊU THIẾT KẾ
Giao diện được thiết kế **tinh gọn tối đa**, loại bỏ toàn bộ các biểu đồ phân tích hay bảng biểu phức tạp, chỉ tập trung vào đúng một chức năng duy nhất:
1. **Nhập 11 thông số hóa lý của mẫu rượu**.
2. **Bấm nút [ DỰ BÁO CHẤT LƯỢNG ] (Submit)**.
3. **Hiển thị ngay lập tức kết quả phán đoán** từ mô hình Champion (Random Forest đã huấn luyện).

---

## 📋 2. DANH SÁCH 11 THÔNG SỐ CẦN NHẬP (INPUT FEATURES)

Bố cục được chia thành **3 nhóm chỉ số trực quan**, mỗi ô nhập đều có sẵn giá trị mặc định hợp lý (dựa trên trung bình thực tế của bộ dữ liệu) để người dùng có thể bấm thử nghiệm ngay mà không cần tự nghĩ số:

| STT | Tên Đặc Trưng (Feature) | Tên Tiếng Việt | Đơn Vị Đo | Khoảng Giá Trị (Min - Max) | Giá Trị Mặc Định |
| :---: | :--- | :--- | :---: | :---: | :---: |
| **Nhóm 1: Axit & Vị Giác** | | | | | |
| 1 | `fixed acidity` | Độ Axit Cố Định (Tartaric) | g/dm³ | 4.6 – 15.9 | **7.4** |
| 2 | `volatile acidity` | Độ Axit Bay Hơi (Acetic) | g/dm³ | 0.12 – 1.58 | **0.70** |
| 3 | `citric acid` | Axit Citric | g/dm³ | 0.00 – 1.00 | **0.00** |
| 4 | `pH` | Độ pH | pH | 2.74 – 4.01 | **3.51** |
| **Nhóm 2: Thành Phần Lên Men & Muối** | | | | | |
| 5 | `residual sugar` | Lượng Đường Dư | g/dm³ | 0.9 – 15.5 | **1.9** |
| 6 | `chlorides` | Muối Clorua (NaCl) | g/dm³ | 0.012 – 0.611 | **0.076** |
| 7 | `alcohol` | Nồng Độ Cồn | % vol | 8.4 – 14.9 | **9.4** |
| 8 | `density` | Tỷ Trọng Rượu | g/cm³ | 0.990 – 1.003 | **0.9978** |
| **Nhóm 3: Chất Bảo Quản Khí** | | | | | |
| 9 | `free sulfur dioxide` | Lưu Huỳnh Đioxit Tự Do (SO₂) | mg/dm³ | 1.0 – 72.0 | **11.0** |
| 10 | `total sulfur dioxide`| Tổng Lưu Huỳnh Đioxit (SO₂) | mg/dm³ | 6.0 – 289.0 | **34.0** |
| 11 | `sulphates` | Hợp Chất Sunfat (K₂SO₄) | g/dm³ | 0.33 – 2.00 | **0.56** |

---

## 🖥️ 3. SƠ ĐỒ KHUNG DÂY GIAO DIỆN (ASCII WIREFRAME)

Giao diện gồm **1 màn hình duy nhất**, căn giữa màn hình máy tính với phong cách thẻ card hiện đại:

```text
+==================================================================================================+
|                       🍷 HỆ THỐNG DỰ BÁO CHẤT LƯỢNG RƯỢU VANG ĐỎ                                  |
|                 Nhập các chỉ số kiểm nghiệm để mô hình AI phân loại tức thì                      |
+==================================================================================================+
|                                                                                                  |
|   ┌─ 📝 NHẬP CÁC THÔNG SỐ KIỂM NGHIỆM HÓA LÝ ────────────────────────────────────────────────┐   |
|   │                                                                                          │   |
|   │   [NHÓM 1: ĐỘ AXIT & VỊ GIÁC]                                                            │   |
|   │   • Độ Axit Cố Định (g/dm³):     [ 7.4       ]   • Độ Axit Bay Hơi (g/dm³): [ 0.70      ]│   |
|   │   • Axit Citric (g/dm³):         [ 0.00      ]   • Độ pH (2.7 - 4.0):       [ 3.51      ]│   |
|   │                                                                                          │   |
|   │   [NHÓM 2: ĐƯỜNG, CỒN & TỶ TRỌNG]                                                        │   |
|   │   • Đường Dư (g/dm³):            [ 1.9       ]   • Nồng Độ Cồn (% vol):     [ 9.4       ]│   |
|   │   • Muối Clorua (g/dm³):         [ 0.076     ]   • Tỷ Trọng Rượu (g/cm³):   [ 0.9978    ]│   |
|   │                                                                                          │   |
|   │   [NHÓM 3: HỢP CHẤT LƯU HUỲNH & BẢO QUẢN]                                                │   |
|   │   • SO₂ Tự Do (mg/dm³):          [ 11.0      ]   • Tổng SO₂ (mg/dm³):       [ 34.0      ]│   |
|   │   • Hợp Chất Sunfat (g/dm³):     [ 0.56      ]                                           │   |
|   │                                                                                          │   |
|   │   ────────────────────────────────────────────────────────────────────────────────────   │   |
|   │   [⚡ Nạp Mẫu Rượu Ngon Thử Nghiệm]   [⚡ Nạp Mẫu Rượu Thường]   [🔄 Đặt Lại Mặc Định]   │   |
|   │                                                                                          │   |
|   │               ┌────────────────────────────────────────────────────────┐                 │   |
|   │               │       🚀 BẤM ĐỂ DỰ BÁO KẾT QUẢ (SUBMIT)                │                 │   |
|   │               └────────────────────────────────────────────────────────┘                 │   |
|   └──────────────────────────────────────────────────────────────────────────────────────────┘   |
|                                                                                                  |
|   ┌─ 🎯 KẾT QUẢ DỰ BÁO CHẤT LƯỢNG TỪ MÔ HÌNH AI ─────────────────────────────────────────────┐   |
|   │                                                                                          │   |
|   │        ┌────────────────────────────────────────────────────────────────────────┐        │   |
|   │        │               🍷 KẾT QUẢ: RƯỢU THƯỢNG HẠNG (CHẤT LƯỢNG CAO)            │        │   |
|   │        │               Điểm Chất Lượng Dự Kiến: Đạt Chuẩn >= 7 / 10             │        │   |
|   │        └────────────────────────────────────────────────────────────────────────┘        │   |
|   │                                                                                          │   |
|   │        • Tỷ lệ tự tin của mô hình (Confidence): 88.5%                                    │   |
|   │        • Mô hình sử dụng: Random Forest Champion Model (Đã tối ưu siêu tham số)          │   |
|   │        • Thời gian xử lý: 0.015 giây                                                     │   |
|   │                                                                                          │   |
|   └──────────────────────────────────────────────────────────────────────────────────────────┘   |
|                                                                                                  |
+==================================================================================================+
```

---

## ⚡ 4. HOẠT ĐỘNG CỦA CÁC NÚT BẤM (BUTTON INTERACTIONS)

1. **Nút chính `[ 🚀 BẤM ĐỂ DỰ BÁO KẾT QUẢ (SUBMIT) ]`:**
   - Thu thập giá trị của cả 11 ô nhập liệu.
   - Gửi yêu cầu ngầm tới API xử lý nội bộ.
   - Ngay lập tức hiển thị hộp kết quả (Màu xanh ngọc 🍷 cho rượu chất lượng cao $\ge 7$, màu xám/vàng 🍾 cho rượu phổ thông $< 7$).
2. **Nút phụ `[ ⚡ Nạp Mẫu Rượu Ngon Thử Nghiệm ]`:**
   - 1-Click tự động điền các thông số của một mẫu rượu thượng hạng đã được chứng minh (VD: Cồn 11.5%, Axit bay hơi 0.32, Citric 0.45, Sunfat 0.78).
3. **Nút phụ `[ ⚡ Nạp Mẫu Rượu Thường ]`:**
   - 1-Click tự động điền các thông số của mẫu rượu phổ thông (VD: Cồn 9.4%, Axit bay hơi 0.70).
4. **Nút phụ `[ 🔄 Đặt Lại Mặc Định ]`:**
   - Khôi phục toàn bộ 11 ô về giá trị trung bình ban đầu.

---

## 🛠️ 5. CẤU TRÚC KỸ THUẬT TRIỂN KHAI (SIÊU NHẸ)

| Thành Phần | Tên Tệp Dự Kiến | Nhiệm Vụ |
| :--- | :--- | :--- |
| **Backend Server** | `app.py` | Sử dụng thư viện chuẩn của Python hoặc FastAPI để nạp mô hình và trả kết quả JSON dự đoán (< 50 dòng code). |
| **Giao Diện Frontend**| `index.html` | 1 tệp HTML duy nhất tích hợp sẵn CSS và JS, không cần cài bất kỳ thư viện frontend nào. |
| **Tệp Chạy 1-Click** | `chay_ung_dung.bat` | Nhấp đúp chuột là tự động khởi động và mở trình duyệt tại `http://localhost:8000`. |

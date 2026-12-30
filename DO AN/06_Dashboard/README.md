# HƯỚNG DẪN KHỞI CHẠY & BẢO VỆ DASHBOARD SCM SAMSUNG

## ĐỀ TÀI: DỰ BÁO RỦI RO GIAO HÀNG TRỄ TRONG CHUỖI CUNG ỨNG SAMSUNG ELECTRONICS

*   **Giảng viên hướng dẫn:** Thầy Trần Mạnh Tường
*   **Học viên thực hiện:** Đinh Nguyễn Huyền Trang - MSSV: 2403700115
*   **Khóa học:** BigData UFM_BD2 • Trường Đại học Quản lý và Công nghệ TPHCM
*   **Nền tảng:** Databricks Lakehouse (Medallion Architecture) + Local Operational Control Tower

---

## 1. HAI PHƯƠNG THỨC KHỞI CHẠY SIÊU NHANH (DUAL-MODE ENGINE)

Dashboard được thiết kế theo kiến trúc **Dual-Mode** hiện đại, đảm bảo hoạt động trơn tru 100% trong mọi điều kiện:

### Cách 1: Khởi chạy Trực tiếp Standalone (Không cần cài đặt, nhấp đúp là chạy)
*   **Nhấp đúp chuột** vào tệp [`index.html`](file:///d:/Ai/BD2/DO%20AN/06_Dashboard/index.html).
*   Giao diện lập tức mở trên trình duyệt (Chrome/Edge/Firefox).
*   Toàn bộ tính năng Live Simulator, Gold Delta Table, Sổ theo dõi Local, Biểu đồ Chart.js và Xuất CSV đều hoạt động hoàn hảo offline.

### Cách 2: Khởi chạy Máy chủ Backend FastAPI (Full-stack Local Mini App)
*   **Nhấp đúp chuột** vào tệp [`run_dashboard.bat`](file:///d:/Ai/BD2/DO%20AN/06_Dashboard/run_dashboard.bat) 
*   *hoặc mở PowerShell tại thư mục này và chạy:*
    ```powershell
    python app.py
    ```
*   Máy chủ FastAPI sẽ kích hoạt tại địa chỉ: `http://127.0.0.1:8000` và tự động mở trình duyệt cho bạn. CSDL SQLite `scm_tracking.db` hoạt động ở chế độ WAL Mode siêu nhanh.

---

## 2. KIẾN TRÚC 5 TAB ĐIỀU HÀNH CHUYÊN NGHIỆP

### A. Hàng Thẻ Chỉ Số KPIs Tổng Quan (Top 5 Metric Cards)
1.  **Quy mô dữ liệu (Volume):** 500,000 vận đơn chuỗi cung ứng (133.5 MB).
2.  **Tỷ lệ trễ cơ sở:** 57.80% (Nỗi đau nghiệp vụ của chuỗi cung ứng toàn cầu).
3.  **Độ chính xác (Accuracy):** 80.68% trên tập kiểm thử độc lập 99,555 đơn.
4.  **ROC-AUC Score:** 0.8873 (88.73% - Năng lực phân loại rủi ro xuất sắc).
5.  **Sổ Giám Sát Cục Bộ:** Cảnh báo các đơn hàng rủi ro cao đang chờ xử lý.

### B. Năm Tab Chức Năng Cốt Lõi

*   **Tab 1: ⚡ Dự Báo & Điều Phối (Live ML Simulator):**
    *   *Bộ nút bấm 1-Click Presets:* Thử nghiệm nhanh các kịch bản điển hình (Rủi ro cực cao, An toàn chuẩn, Tắc nghẽn cảng hub, Ngẫu nhiên).
    *   *Đồng hồ đo rủi ro (Risk Gauge):* Phân dải màu trực quan (Xanh: An toàn, Vàng: Chú ý, Đỏ: Rủi ro cao).
    *   *Khuyến nghị điều hướng động (Dynamic Routing):* Tự động đề xuất nâng hạng bay và cảnh báo SLA B2B trước 48h.
    *   *Nút lưu vào Sổ theo dõi:* Đồng bộ tức thì vào CSDL.

*   **Tab 2: ⚠️ Lô Hàng Giá Trị Cao (Gold Delta Table):**
    *   Trích xuất từ tầng Gold Databricks Lakehouse: Quản lý các lô hàng bán dẫn 3nm, Galaxy S26 Ultra, Z Fold7 trị giá $300,000 - $500,000 USD.
    *   Bộ lọc đa chiều theo Cơ sở sản xuất (SEVT Thái Nguyên, SEV Bắc Ninh, SEHC TP.HCM, Austin, Gumi).
    *   Nút bấm **"⚡ Điều Phối Khẩn"** kích hoạt luồng ưu tiên ngay trên bảng.
    *   Hỗ trợ xuất tệp tin CSV Gold Table để báo cáo kiểm toán.

*   **Tab 3: 📋 Sổ Theo Dõi Vận Đơn (Local Tracker):**
    *   Quản lý danh sách vận đơn nội bộ lưu trữ trên SQLite WAL mode.
    *   Bộ lọc nhanh (Tất cả, Rủi ro cao, Đã xử lý).
    *   Nút **"⚡ Cứu Đơn"** và nút Xóa đơn hàng.
    *   Xuất file CSV báo cáo vận hành.

*   **Tab 4: 📊 Biểu Đồ Phân Tích (Spark SQL EDA):**
    *   *Biểu đồ 1:* Tỷ lệ trễ theo Phương thức vận tải (Air Standard, Trucking, Ocean FCL, Air Express).
    *   *Biểu đồ 2:* Xếp hạng rủi ro theo Thị trường đích từ Window Function `DENSE_RANK()` (Bắc Mỹ ~70.05%, Tây Âu ~61.87%).
    *   *Biểu đồ 3:* Tác động then chốt của Cảm biến IoT (Cảnh báo va đập Shock Alert đẩy rủi ro trễ lên **97.35% - 97.68%** do bắt buộc kiểm định an toàn bay).
    *   *Biểu đồ 4:* Top 10 đặc trưng quan trọng nhất (Feature Importances) từ mô hình Random Forest Spark MLlib.

*   **Tab 5: 💡 3 Chiến Lược Quản Trị Đề Xuất:**
    *   *Chiến lược 1 (Dynamic Order Routing):* Rút ngắn thời gian vận chuyển từ 28 ngày xuống 4 ngày.
    *   *Chiến lược 2 (Proactive SLA Alert):* Cảnh báo sớm đối tác bán lẻ B2B trước 48 giờ giúp miễn trừ phạt SLA (tiết kiệm hàng triệu USD).
    *   *Chiến lược 3 (Regional Buffer Hub Repositioning):* Bố trí kho đệm vệ tinh khu vực đảm bảo giao chặng cuối trong $\le 24$ giờ.

---

## 3. KỊCH BẢN THUYẾT TRÌNH BẢO VỆ VỚI THẦY TRẦN MẠNH TƯỜNG (4 PHÚT)

1.  **Mở đầu (1 phút):**
    *   Mở Dashboard và trình bày: *"Thưa Thầy, em xin phép báo cáo kết quả đồ án qua Bảng điều khiển Quản trị Chuỗi cung ứng (Samsung SCM Control Tower) này. Hệ thống được đóng gói từ kết quả pipeline Medallion Databricks và mô hình Random Forest."*
    *   Chỉ vào hàng thẻ KPI trên cùng: 500,000 dòng, ROC-AUC đạt 0.8873, Accuracy đạt 80.68%.

2.  **Trình diễn Live Demo (1.5 phút):**
    *   Tại **Tab 1**, bấm nút preset *"🚨 Kịch bản Rủi ro Cực cao"*: Lô hàng Galaxy S26 Ultra đi Bắc Mỹ bằng đường biển, gặp cảm biến va đập IoT $\rightarrow$ Nhấn *"⚡ CHẠY DỰ BÁO AI"*.
    *   Chỉ vào đồng hồ đo xác suất trễ **> 86%** và giải thích thuật toán tự động đề xuất Dynamic Routing (chuyển sang Air Express và cảnh báo đại lý B2B trước 48h).
    *   Bấm *"💾 LƯU VÀO SỔ THEO DÕI"* để chứng minh tính năng tích hợp dữ liệu.

3.  **Trình bày Gold Delta Table & Phân tích Insight (1 phút):**
    *   Chuyển sang **Tab 2 (Gold Delta Table)**: Lọc cơ sở *"SEVT Thái Nguyên"* và giải thích cách trung tâm điều phối giám sát các kiện hàng bán dẫn và smartphone cao cấp.
    *   Chuyển sang **Tab 4 (Biểu Đồ)**: Nhấn mạnh insight từ Window Function `DENSE_RANK()` (Bắc Mỹ & Tây Âu là 2 điểm nóng rủi ro nhất) và Cảm biến va đập IoT đẩy rủi ro trễ lên trên 97%.

4.  **Kết luận (30 giây):**
    *   Chuyển sang **Tab 5**, tóm tắt 3 chiến lược kinh doanh giúp Samsung Electronics chuyển từ thế "chữa cháy thụ động" sang "dự báo và phòng ngừa chủ động".
    *   Bấm nút **"🖨️ In Báo Cáo / PDF"** ở góc phải trên cùng để xuất báo cáo nghiệm thu hoàn chỉnh.

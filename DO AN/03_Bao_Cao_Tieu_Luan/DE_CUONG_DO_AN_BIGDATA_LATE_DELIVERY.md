# BÁO CÁO ĐỀ CƯƠNG ĐỒ ÁN CUỐI KHÓA BIG DATA

## ĐỀ TÀI: DỰ ĐOÁN RỦI RO GIAO HÀNG TRỄ (LATE DELIVERY RISK PREDICTION) TRONG CHUỖI CUNG ỨNG THIẾT BỊ ĐIỆN TỬ TOÀN CẦU CỦA SAMSUNG ELECTRONICS

*   **Giảng viên hướng dẫn:** Trần Mạnh Tường
*   **Người thực hiện đề tài:** Đinh Nguyễn Huyền Trang
*   **Mã số sinh viên (MSSV):** 2403700115
*   **Trường:** Trường Đại học Quản lý và Công nghệ TPHCM
*   **Khóa học:** BigData UFM_BD2
*   **Môi trường triển khai:** Databricks Lakehouse Platform (Databricks Community Edition)
*   **Công nghệ cốt lõi:** PySpark DataFrame, Spark SQL, Spark MLlib, Delta Lake Medallion Architecture (Bronze - Silver - Gold)
*   **Lĩnh vực chuyên ngành:** Logistics, Chuỗi Cung Ứng Toàn Cầu & Vận Tải (Supply Chain & Transportation)

---

## I. TÍNH CẤP THIẾT CỦA ĐỀ TÀI & BÀI TOÁN KINH DOANH (BUSINESS PAIN POINT)

### 1. Bối cảnh thực tiễn chuỗi cung ứng toàn cầu Samsung Electronics
Trong ngành công nghiệp công nghệ cao, chuỗi cung ứng toàn cầu của Samsung Electronics (tập trung sản xuất quy mô lớn tại các tổ hợp SEVT Thái Nguyên, SEV Bắc Ninh, SEHC TP.HCM và phân phối đi Bắc Mỹ, Châu Âu, Đông Á) với các dòng thiết bị điện tử giá trị cao (Flagship Smartphones Galaxy S26 Ultra / Z Fold, High-end Laptops, Smart TVs 8K, Linh kiện bán dẫn Wafer 3nm) sở hữu những đặc tính vận hành vô cùng khắt khe:
1. **Giá trị hàng hóa đơn vị cực lớn:** Mỗi lô hàng container hoặc pallet vận chuyển hàng không có giá trị từ hàng trăm nghìn đến hàng chục triệu USD.
2. **Vòng đời sản phẩm ngắn & Tốc độ giảm giá nhanh:** Thiết bị điện tử tiêu dùng mất giá trị theo từng tuần nếu chậm trễ ngày ra mắt hoặc mở bán toàn cầu.
3. **Áp lực cam kết thời gian giao hàng (Service Level Agreement - SLA):** Các hợp đồng B2B cung cấp thiết bị cho chuỗi bán lẻ quốc tế (Best Buy, Amazon, Thế Giới Di Động, FPT Shop) hoặc nhà mạng viễn thông (Verizon, AT&T, Viettel) quy định mức phạt vi phạm giao trễ cực kỳ nặng nề (lên đến 5-10% giá trị hợp đồng mỗi tuần trễ).

### 2. Nỗi đau của doanh nghiệp (Business Pain Points)
*   **Tắc nghẽn logistics xuyên lục địa:** Thời tiết cực đoan, quá tải tại cảng hàng không quốc tế (Incheon, Nội Bài, Frankfurt, Los Angeles), thủ tục kiểm tra hải quan kéo dài đối với hàng công nghệ cao có pin lithium-ion.
*   **Phản ứng thụ động:** Các hệ thống ERP/TMS truyền thống chỉ phát hiện trễ hạn khi hàng hóa đã quá hạn giao, khiến doanh nghiệp không kịp trở tay, phải chịu phạt SLA và làm đứt gãy dây chuyền sản xuất Just-In-Time (JIT).
*   **Tồn đọng vốn lưu động (Working Capital):** Hàng tỷ đồng nằm im trên lộ trình vận chuyển, làm tăng chi phí bảo hiểm và rủi ro hỏng hóc/thất thoát linh kiện tinh xảo.

### 3. Giải pháp đột phá bằng Big Data & AI
Xây dựng hệ thống học máy phân tán (Distributed Machine Learning) trên nền tảng **Databricks Lakehouse** có khả năng:
*   Phân tích hàng trăm nghìn giao dịch vận chuyển lịch sử kết hợp thông số vận hành (cự ly, hãng vận tải DHL/FedEx/Samsung SDS, cảng trung chuyển, điều kiện thời tiết, chỉ số nghẽn cảng, cảnh báo cảm biến IoT).
*   Dự báo chính xác **xác suất trễ hạn (Late Delivery Risk)** ngay từ thời điểm tạo đơn hàng và xuất xưởng.
*   Kích hoạt cơ chế **Điều hướng đơn hàng thông minh (Dynamic Order Routing)**: tự động nâng cấp sang vận chuyển hỏa tốc hoặc ưu tiên thông quan đối với các đơn hàng có nguy cơ trễ cao.

---

## II. GHI CHÚ VỀ NGUỒN GỐC VÀ TÍNH CHẤT CỦA BỘ DỮ LIỆU (DATA SOURCE NOTE)

Nhằm đảm bảo tính minh bạch học thuật và tuân thủ các quy định về đạo đức nghiên cứu, tác giả làm rõ bản chất và nguồn gốc của tập dữ liệu nghiên cứu như sau:

*   **Tính bảo mật doanh nghiệp (Confidentiality & Trade Secret):** Toàn bộ số liệu vận đơn chi tiết, nhật ký hệ thống TMS/WMS và thông tin đối tác thực tế của Samsung Electronics và Samsung SDS Cello là bí mật kinh doanh tuyệt mật (Confidential Trade Secret), chịu sự ràng buộc nghiêm ngặt bởi các điều khoản bảo mật (Non-Disclosure Agreement - NDA) nên không được phép công khai ra bên ngoài doanh nghiệp.
*   **Phương pháp luận xây dựng dữ liệu (Enterprise Simulation Methodology):** Để giải quyết bài toán và đáp ứng chuẩn mực xử lý Dữ liệu lớn (Big Data) của môn học, tập dữ liệu **`Samsung_Electronics_Supply_Chain_500K.csv` (500.000 bản ghi, 22 thuộc tính)** được tạo dựng theo phương pháp mô phỏng doanh nghiệp chuẩn hóa (High-Fidelity Enterprise Synthetic SCM Dataset).
*   **Cơ sở thực tiễn và tính chân thực cao:** Tập dữ liệu phản ánh chính xác cấu trúc mạng lưới chuỗi cung ứng thực tế của Samsung tại Việt Nam (các nhà máy SEVT Thái Nguyên, SEV Bắc Ninh, SEHC TP.HCM) kết nối với các hub công nghệ quốc tế (Gumi Hàn Quốc, Austin Mỹ), danh mục sản phẩm chủ lực (Galaxy S/Fold, TV, Chip bán dẫn), cự ly vận chuyển liên lục địa (800 - 15.000 km), chỉ số tắc nghẽn cảng biển/sân bay và các cảnh báo cảm biến IoT (quá nhiệt pin lithium, va đập chấn động).
*   **Chuẩn mực đối chiếu học thuật:** Bộ dữ liệu được chuẩn hóa tương thích với cấu trúc biến số của bộ dữ liệu nghiên cứu chuỗi cung ứng mở quốc tế **DataCo Smart Supply Chain Dataset** (chuẩn Benchmark uy tín trên Kaggle của DataCo Global).

---

## III. ĐẶC TÍNH DỮ LIỆU LỚN THEO MÔ HÌNH 5Vs (BIG DATA 5Vs FRAMEWORK)

| Đặc tính 5Vs | Biểu hiện trong Bài toán Chuỗi cung ứng Toàn cầu Samsung Electronics |
| :--- | :--- |
| **1. Volume (Quy mô)** | Dữ liệu quy mô **500.000 dòng**, dung lượng 133.5 MB dạng CSV/Delta Lake, vượt xa giới hạn xử lý ổn định của Excel truyền thống, đòi hỏi tính toán song song phân tán (PySpark RDD/DataFrame). |
| **2. Velocity (Tốc độ)** | Dữ liệu vận đơn, nhật ký quét mã barcode tại các trạm trung chuyển (Cross-docking Hubs) và tín hiệu cảm biến IoT được nạp liên tục theo thời gian thực từ hệ thống TMS/WMS toàn cầu. |
| **3. Variety (Đa dạng)** | Kết hợp nhiều định dạng dữ liệu: Dữ liệu giao dịch có cấu trúc (bảng đơn hàng, cự ly, chi phí, hãng tàu), dữ liệu bán cấu trúc (log cảm biến nhiệt độ/chấn động IoT, dữ liệu địa lý GPS Lat/Long, dự báo thời tiết). |
| **4. Veracity (Độ tin cậy)** | Xử lý dữ liệu thực tế tồn tại nhiều giá trị khuyết thiếu (Missing values), ngoại lai (Outliers do lỗi cảm biến GPS), độ trễ cập nhật trạng thái hải quan bằng pipeline phân tán PySpark. |
| **5. Value (Giá trị kinh tế)** | Giá trị ứng dụng thực tiễn cao: Giúp giảm **25% - 35%** tỷ lệ đơn hàng trễ hạn, tiết kiệm hàng triệu USD tiền phạt hợp đồng SLA, nâng cao mức độ hài lòng của đối tác bán lẻ B2B và duy trì uy tín thương hiệu Samsung. |

---

## IV. KIẾN TRÚC LUỒNG DỮ LIỆU MEDALLION LAKEHOUSE TRÊN DATABRICKS

```
[ Nguồn Dữ Liệu Chuỗi Cung Ứng Samsung Electronics (CSV 500K Dòng / IoT Logs) ]
                           │
                           ▼  (Bước 1: Ingestion & Storage)
┌─────────────────────────────────────────────────────────────┐
│ BRONZE LAYER (Delta Lake: raw_electronics_shipping_bronze)   │
│ - Lưu trữ dữ liệu thô nguyên bản trên DBFS                   │
│ - Bật tính năng ACID Transactions & Time Travel             │
└─────────────────────────────────────────────────────────────┘
                           │
                           ▼  (Bước 2 & 3: Distributed Cleaning & Feature Engineering)
┌─────────────────────────────────────────────────────────────┐
│ SILVER LAYER (Delta Lake: cleaned_electronics_shipping_silver)│
│ - PySpark DataFrame & Spark SQL lọc trùng, điền missing      │
│ - Chuẩn hóa biến số, loại bỏ rò rỉ dữ liệu (No Data Leakage)│
│ - Tính toán các chỉ số KPIs kinh doanh & trực quan hóa      │
└─────────────────────────────────────────────────────────────┘
                           │
                           ▼  (Bước 4: Distributed Spark MLlib Pipeline)
┌─────────────────────────────────────────────────────────────┐
│ GOLD LAYER (Delta Lake: late_delivery_predictions_gold)     │
│ - Spark MLlib: VectorAssembler, StandardScaler, StringIndexer│
│ - Huấn luyện mô hình: LogisticRegression, RandomForest, GBT  │
│ - Tinh chỉnh siêu tham số với CrossValidator & Evaluator     │
└─────────────────────────────────────────────────────────────┘
                           │
                           ▼  (Bước 5: Business Insights & Strategy)
[ Bảng Điều Khiển Quản Trị Databricks Dashboard & Chiến Lược Phân Luồng Đơn Hàng ]
```

---

## V. QUY TRÌNH 5 BƯỚC TRIỂN KHAI THEO CHUẨN ĐỒ ÁN DATABRICKS

1. **Bước 1 (Bronze Layer):** Nạp tệp dữ liệu CSV 500.000 dòng vào DBFS và lưu vào bảng Delta `raw_electronics_shipping_bronze`.
2. **Bước 2 (Silver Layer):** Loại bỏ triệt để rò rỉ dữ liệu (loại `Actual_Transit_Days` và `Delay_Days`), chuẩn hóa đặc trưng bằng PySpark DataFrame.
3. **Bước 3 (Spark SQL Analytics):** Truy vấn thống kê tỷ lệ trễ hạn theo phương thức vận tải, cự ly km, hiệu suất đối tác (Samsung SDS, DHL, FedEx, UPS) và cảnh báo cảm biến IoT chấn động/nhiệt độ.
4. **Bước 4 (Gold Layer):** Xây dựng Spark MLlib Pipeline (VectorAssembler, StringIndexer, RandomForestClassifier) và đánh giá độ chính xác (ROC-AUC, Precision, Recall, F1-Score).
5. **Bước 5 (Khuyến nghị quản trị):** Đề xuất 3 chiến lược: Điều hướng đơn hàng động (Dynamic Routing), Cảnh báo sớm đối tác bán lẻ trước 48h, và Bố trí kho đệm vệ tinh tại các thị trường trọng điểm.

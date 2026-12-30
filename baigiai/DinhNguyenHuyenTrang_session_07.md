# BÁO CÁO BÀI TẬP BUỔI 07
**Môn học:** Big Data Ingestion
**Họ và tên sinh viên:** Đinh Nguyễn Huyền Trang
**Mã số sinh viên (MSSV):** 2403700115
**Lớp/Nhóm:** Đại học Quản lý và Công nghệ TPHCM

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Giải thích khái niệm "Cloud-Native Ingestion" và nêu 2 điểm khác biệt lớn nhất về mặt vận hành so với các công cụ Ingestion truyền thống tự cài đặt (On-Premise) như Apache Sqoop.
- **Trả lời:**
  - **Cloud-Native Ingestion:** Là các dịch vụ thu nhập dữ liệu được xây dựng và quản lý hoàn toàn bởi nhà cung cấp đám mây (AWS Glue, Azure Data Factory), không cần cài đặt hay bảo trì phần cứng/phần mềm.
  - **2 khác biệt lớn:**
    1. **Không cần quản lý hạ tầng (Serverless):** Sqoop đòi hỏi cài đặt trên cụm Hadoop và quản lý phiên bản, driver JDBC. Cloud-Native tự co giãn tài nguyên tự động theo khối lượng công việc.
    2. **Tích hợp sẵn với hệ sinh thái đám mây:** AWS Glue kết nối trực tiếp S3, Redshift, RDS chỉ qua giao diện cấu hình. Sqoop phải cài thêm connector thủ công cho từng hệ thống.

**Câu 2:** *(R/U)* Trình bày định nghĩa và vai trò của AWS Glue Catalog. Tại sao việc quản lý siêu dữ liệu (Metadata) tập trung lại quan trọng trong một hệ thống Data Lake trên đám mây?
- **Trả lời:**
  - **AWS Glue Catalog:** Là kho siêu dữ liệu (Metadata store) tập trung trên AWS, lưu thông tin về cấu trúc của các dataset (tên bảng, tên cột, kiểu dữ liệu, vị trí file trên S3).
  - **Tầm quan trọng:** Data Lake chứa hàng triệu tệp thô trên S3 không có cấu trúc. Nếu không có Catalog, các công cụ phân tích (Athena, Spark, Redshift) không thể biết tệp CSV nào chứa bảng gì, cột nào là gì. Catalog cung cấp "bản đồ" thống nhất để mọi công cụ đều dùng chung một cách hiểu về dữ liệu.

**Câu 3:** *(R/U)* Trong dịch vụ Azure Data Factory (ADF), hãy giải thích vai trò của 3 thành phần cốt lõi: Linked Services, Datasets, và Pipelines. Các thành phần này liên kết với nhau như thế nào?
- **Trả lời:**
  - **Linked Services (Dịch vụ liên kết):** Lưu thông tin kết nối (Connection String) đến hệ thống nguồn/đích như SQL Server, Azure Blob, API. Đóng vai trò như "thẻ truy cập" cho phép ADF kết nối vào hệ thống đó.
  - **Datasets (Tập dữ liệu):** Định nghĩa đối tượng dữ liệu cụ thể cần đọc/ghi (bảng cụ thể trong SQL, file cụ thể trong Blob Storage) dựa trên Linked Service. Đóng vai trò như "con trỏ" chỉ đến dữ liệu cụ thể.
  - **Pipelines (Đường ống):** Chuỗi các hoạt động (Activities) được lên lịch và điều phối. Mỗi Activity sử dụng các Datasets để xác định nguồn và đích của dữ liệu.
  - **Liên kết:** Pipeline → dùng Activity → trỏ đến Dataset → dùng Linked Service để kết nối.

**Câu 4:** *(R/U)* Kiến trúc Data Lakehouse là gì? Hãy giải thích làm thế nào mà các định dạng bảng mở như Delta Lake hoặc Apache Iceberg giúp mang lại các tính chất giao dịch ACID của Data Warehouse đặt lên trên nền lưu trữ giá rẻ của Data Lake.
- **Trả lời:**
  - **Data Lakehouse:** Kiến trúc tích hợp Data Warehouse và Data Lake: lưu dữ liệu thô trên Object Storage giá rẻ (S3/ADLS) nhưng bổ sung lớp quản trị giao dịch ACID và schema.
  - **Cơ chế của Delta Lake:** Mỗi bảng Delta Lake thực chất là tập hợp các tệp Parquet + tệp nhật ký giao dịch `_delta_log`. Khi ghi dữ liệu, thao tác được ghi vào log trước; chỉ khi log xác nhận thành công, dữ liệu mới được coi là đã commit (Atomicity). Nhiều tiến trình đọc/ghi đồng thời được điều phối qua log để không xung đột (Isolation). Kết quả là Data Lake thông thường có thêm khả năng Update/Delete/ACID như Data Warehouse.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết một đoạn mã cấu hình JSON giả lập định nghĩa một **Linked Service** trong Azure Data Factory để kết nối tới tài khoản Azure Blob Storage.
- **Đoạn mã JSON cấu hình:**
```json
{
  "name": "AzureBlobStorageLinkedService",
  "type": "Microsoft.DataFactory/factories/linkedservices",
  "properties": {
    "type": "AzureBlobStorage",
    "typeProperties": {
      "connectionString": "DefaultEndpointsProtocol=https;AccountName=mydatalake;AccountKey=<your_storage_key>;EndpointSuffix=core.windows.net"
    }
  }
}
```

**Câu 6:** *(Ap)* Viết mã script Python (sử dụng thư viện PySpark) để ghi một Spark DataFrame vào thư mục lưu trữ dưới định dạng bảng **Delta Lake** trên Cloud Storage.
- **Mã nguồn Python:**
```python
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("WriteDeltaLake") \
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") \
    .getOrCreate()

# Tạo DataFrame mẫu
data = [("ORD001", "Laptop", 1500.0), ("ORD002", "Phone", 800.0)]
df = spark.createDataFrame(data, ["order_id", "product", "price"])

# Ghi vào Delta Lake
df.write.format("delta").mode("overwrite").save("s3://my-datalake/delta/orders/")

print("Ghi Delta Lake thành công!")
```

**Câu 7:** *(Ap)* Viết mã SQL để thực hiện truy vấn lịch sử thay đổi (Time Travel) trong Delta Lake, cho phép đọc dữ liệu của bảng tại một phiên bản (Version) cũ (ví dụ phiên bản số 5).
- **Câu lệnh SQL:**
```sql
-- Truy vấn dữ liệu tại phiên bản số 5 (Time Travel by Version)
SELECT * FROM orders VERSION AS OF 5;

-- Hoặc truy vấn theo thời điểm cụ thể (Time Travel by Timestamp)
SELECT * FROM orders TIMESTAMP AS OF '2026-08-01 00:00:00';
```

**Câu 8:** *(Ap)* Thiết kế sơ đồ luồng dữ liệu (Data Flow) dạng văn bản thể hiện đường ống di chuyển dữ liệu từ S3 sang Lakehouse.
- **Sơ đồ thiết kế:**
```
[Nguồn dữ liệu]          [Xử lý & Làm sạch]      [Lưu trữ Lakehouse]
┌─────────────────┐       ┌─────────────────┐      ┌──────────────────┐
│  Amazon S3 Raw  │──────►│   AWS Glue Job  │─────►│  Delta Lake trên │
│  (CSV/JSON thô) │       │ (PySpark Script)│      │  S3 (Parquet +   │
└─────────────────┘       └────────┬────────┘      │  _delta_log)     │
                                   │               └──────────────────┘
                          ┌────────▼────────┐               │
                          │  AWS Glue Data  │               │
                          │  Catalog (Meta) │◄──────────────┘
                          └─────────────────┘
                                   │
                          ┌────────▼────────┐
                          │  Amazon Athena  │
                          │  (Truy vấn SQL) │
                          └─────────────────┘
```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 9:** *(An/Ev)* Phân tích sự đánh đổi (trade-off) về mặt chi phí và hiệu năng khi chọn giữa: (1) Sử dụng dịch vụ ETL không máy chủ (AWS Glue) và (2) Tự dựng cụm máy chủ ảo EC2 chạy Spark.
- **Trả lời:**
  - *AWS Glue (Serverless):* Trả tiền theo số DPU-giờ thực tế sử dụng. Không cần quản lý cluster, tự động co giãn. Phù hợp cho khối lượng công việc không đều, ít kỹ sư vận hành. Nhược điểm: chi phí mỗi DPU-giờ đắt hơn, khởi động chậm hơn (cold start 1-2 phút).
  - *EC2 + Spark tự dựng:* Chi phí cố định theo giờ, tốt hơn khi tải cao liên tục. Cần đội kỹ sư quản lý cluster, cập nhật phiên bản. Phù hợp doanh nghiệp lớn có tải ổn định 24/7.

**Câu 10:** *(An/Ev)* Trong Azure Data Factory, cơ chế "Integration Runtime" (IR) đóng vai trò gì? Tại sao phải dùng "Self-hosted IR" khi lấy dữ liệu từ On-Premise SQL Server lên Azure Cloud?
- **Trả lời:**
  - **Integration Runtime:** Là cơ sở hạ tầng tính toán thực thi các hoạt động di chuyển dữ liệu trong ADF.
  - **Self-hosted IR:** Khi SQL Server nằm trong mạng nội bộ doanh nghiệp (không có IP public), Azure Cloud không thể kết nối trực tiếp qua internet. Self-hosted IR là phần mềm cài trên máy chủ nội bộ, đóng vai trò cầu nối đường hầm bảo mật (Secure Tunnel) từ mạng nội bộ ra Azure, cho phép ADF kéo dữ liệu từ On-Premise mà không cần mở firewall.

**Câu 11:** *(An/Ev)* Giải thích khái niệm "Schema Evolution" (Tiến hóa lược đồ) trong Delta Lake. Làm thế nào hệ thống ngăn chặn việc ghi dữ liệu bị sai lệch cấu trúc?
- **Trả lời:**
  - **Schema Evolution:** Khả năng cho phép bảng Delta thay đổi cấu trúc (thêm cột, đổi kiểu dữ liệu) theo thời gian mà không cần tạo lại bảng.
  - **Cơ chế ngăn chặn sai lệch:** Mặc định Delta Lake bật chế độ **Schema Enforcement** — nếu luồng dữ liệu mới có cấu trúc không khớp schema hiện tại, Delta sẽ ném lỗi và từ chối ghi. Để thay đổi schema hợp lệ, phải dùng tùy chọn `.option("mergeSchema", "true")` khi ghi dữ liệu.

**Câu 12:** *(An/Ev)* Phân tích sự khác biệt về mục đích sử dụng và các tính năng chính giữa 3 định dạng bảng mở phổ biến: Delta Lake, Apache Iceberg, và Apache Hudi.
- **Trả lời:**
  - **Delta Lake:** Được Databricks phát triển, tích hợp sâu với Spark/Databricks. Mạnh về Time Travel, Schema Enforcement, MERGE INTO.
  - **Apache Iceberg:** Netflix phát triển, thiết kế tối ưu cho kiến trúc Multi-Engine (Spark, Flink, Trino, Hive cùng dùng). Mạnh về phân vùng ẩn (Hidden Partitioning) và Row-level delete.
  - **Apache Hudi:** Uber phát triển, tối ưu cho bài toán upsert (cập nhật + chèn) với độ trễ thấp. Mạnh về Copy-on-Write và Merge-on-Read cho dữ liệu thay đổi liên tục.

**Câu 13:** *(An/Ev)* Hiện tượng "Small File Problem" sẽ ảnh hưởng đến hiệu năng truy vấn như thế nào? Delta Lake giải quyết vấn đề này bằng tính năng gì?
- **Trả lời:**
  - **Ảnh hưởng:** Khi có hàng triệu tệp nhỏ (vài KB mỗi tệp), Spark phải mở và đọc từng tệp riêng lẻ, gây overhead I/O cực lớn. Ví dụ: đọc 1TB từ 1 tệp nhanh hơn đọc 1TB từ 1 triệu tệp 1MB do chi phí metadata và kết nối mạng.
  - **Giải pháp của Delta Lake:** Lệnh `OPTIMIZE` tự động đọc các tệp nhỏ và hợp nhất (compact) chúng thành các tệp lớn hơn (thường ~128MB mỗi tệp). Kết hợp với **Z-ORDER** để sắp xếp dữ liệu theo nhiều cột lọc thường dùng, giúp truy vấn chỉ đọc ít tệp nhất có thể.

**Câu 14:** *(An/Ev)* Phản biện nhận định: "Với sự ra đời của Data Lakehouse, doanh nghiệp hoàn toàn không cần xây dựng hệ thống Data Warehouse đắt đỏ nữa."
- **Trả lời:**
  - Nhận định này **quá tuyệt đối và chưa chính xác** trong một số trường hợp. Lakehouse rất mạnh cho phân tích exploratory và ML, nhưng Data Warehouse chuyên biệt (Redshift, Snowflake) vẫn vượt trội khi:
    1. Cần tốc độ truy vấn BI cực nhanh trên tập dữ liệu đã chuẩn hóa cao.
    2. Phục vụ hàng trăm người dùng Business đồng thời không có kiến thức kỹ thuật.
    3. Tuân thủ kiểm toán tài chính yêu cầu cơ sở dữ liệu có kiểm soát truy cập chi tiết. Lakehouse bổ sung cho DWH chứ chưa hoàn toàn thay thế.

**Câu 15:** *(An/Ev)* Tại sao tính năng "Time Travel" của Delta Lake lại cực kỳ có giá trị trong các ứng dụng máy học (Machine Learning) và kiểm toán tài chính?
- **Trả lời:**
  - **Trong ML:** Khi mô hình AI đưa ra dự báo sai, đội kỹ thuật cần tái tạo lại chính xác tập dữ liệu huấn luyện tại thời điểm mô hình được train để debug. Time Travel cho phép truy vấn `VERSION AS OF N` để tái hiện chính xác trạng thái dữ liệu quá khứ.
  - **Trong kiểm toán tài chính:** Kiểm toán viên yêu cầu bằng chứng về dữ liệu tại một thời điểm cụ thể (cuối quý, cuối năm). Time Travel cung cấp lịch sử bất biến của mọi thay đổi dữ liệu, phục vụ yêu cầu pháp lý SOX, GDPR.

**Câu 16:** *(An/Ev)* Ngoài chi phí tính toán của Glue, doanh nghiệp cần lưu ý đến các loại chi phí nào khác phát sinh từ phía S3 và mạng khi chạy Glue Job?
- **Trả lời:**
  - **Chi phí S3 Request:** Mỗi thao tác GET/PUT/LIST file đều tính tiền ($0.0004/1,000 requests). Glue Job đọc/ghi nhiều tệp nhỏ sẽ phát sinh hàng triệu request.
  - **Chi phí S3 Storage:** Dữ liệu trung gian (staging) và nhiều phiên bản Delta Log được lưu trữ tốn phí.
  - **Chi phí Data Transfer (Egress):** Nếu Glue Job ở Region A đọc dữ liệu từ S3 ở Region B, sẽ phát sinh phí truyền dữ liệu giữa các Region (~$0.02/GB).

**Câu 17:** *(An/Ev)* Giải thích cơ chế "ACID Transactions" được đảm bảo trong Delta Lake như thế nào khi có nhiều ứng dụng cùng lúc ghi và đọc dữ liệu.
- **Trả lời:**
  - Delta Lake sử dụng cơ chế **Optimistic Concurrency Control** thông qua tệp `_delta_log`:
    - Khi ghi, mỗi writer thêm một entry vào log theo thứ tự tăng dần.
    - Nếu 2 writer cùng cố ghi vào cùng version, writer thứ 2 sẽ phát hiện conflict và phải retry.
    - Reader luôn đọc snapshot nhất quán tại thời điểm bắt đầu query (Snapshot Isolation), không bị ảnh hưởng bởi giao dịch đang ghi đồng thời.

**Câu 18:** *(An/Ev)* So sánh sự khác nhau về mặt ứng dụng giữa Azure Data Factory (Orchestration) và Azure Databricks (Computation).
- **Trả lời:**
  - **Azure Data Factory (Điều phối):** Công cụ lên lịch và điều phối (Orchestrator). Kéo-thả để thiết kế pipeline, lên lịch chạy tự động, quản lý phụ thuộc giữa các bước. Không tự mình xử lý dữ liệu nặng.
  - **Azure Databricks (Tính toán):** Nền tảng thực thi Spark, thực sự xử lý và biến đổi dữ liệu quy mô lớn, huấn luyện mô hình ML. Cần viết code PySpark/SQL.
  - **Kết hợp lý tưởng:** ADF kích hoạt Databricks Job như một bước trong pipeline (ADF làm nhạc trưởng, Databricks làm nhạc công tính toán).

**Câu 19:** *(An/Ev)* Đánh giá rủi ro "Vendor Lock-in" khi sử dụng các công cụ ETL độc quyền của hãng Cloud. Đề xuất giải pháp thiết kế pipeline để dịch chuyển Multi-Cloud.
- **Trả lời:**
  - **Rủi ro Vendor Lock-in:** Pipeline viết trên AWS Glue sử dụng cú pháp DynamicFrame đặc trưng của Glue không thể chạy được trên Azure hay GCP. Nếu AWS tăng giá hoặc ngừng dịch vụ, chi phí di chuyển sang Cloud khác cực lớn.
  - **Giải pháp thiết kế Multi-Cloud:** Viết toàn bộ logic biến đổi bằng **Apache Spark thuần** (PySpark chuẩn), đặt trong container Docker. Chỉ dùng Cloud service làm nơi chạy (compute layer), không dùng API độc quyền. Lưu dữ liệu bằng **Delta Lake / Iceberg** (định dạng mở), không dùng Redshift Spectrum hay BigQuery-specific formats.

**Câu 20:** *(An/Ev)* Tư vấn phương án thiết kế Data Lakehouse tối giản trên Cloud cho một startup tài chính với ngân sách khoảng 500 USD/tháng.
- **Trả lời:**
  - *Phương án tối giản chi phí:*
    1. **Lưu trữ:** Amazon S3 Standard-IA (~$0.0125/GB/tháng) hoặc Cloudflare R2 (miễn phí 10GB).
    2. **Định dạng bảng:** Delta Lake (mã nguồn mở, miễn phí).
    3. **ETL:** AWS Glue chạy theo lịch hàng đêm, chỉ trả tiền khi chạy (~$0.44/DPU-giờ, ước tính 50-100 USD/tháng).
    4. **Truy vấn:** Amazon Athena ($5/TB quét, ước tính 50 USD/tháng cho startup nhỏ).
    5. **Tổng ước tính:** ~250-350 USD/tháng, còn ngân sách dự phòng.
---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
- **Điểm đánh giá:** **10/10**
- **Nhận xét:** Bài làm trình bày xuất sắc các khái niệm Cloud Ingestion hiện đại (AWS Glue, Azure Data Factory, Delta Lake). Đoạn mã JSON Linked Service, mã PySpark ghi Delta Lake và câu lệnh SQL Time Travel đều đạt chuẩn chính xác cao. Phân tích chi phí và giải pháp kiến trúc Lakehouse cho startup rất thực tế.

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** *Trong kiến trúc Delta Lake, nếu hai tiến trình cùng cố gắng ghi dữ liệu (Concurrent Writes) vào cùng một bảng tại cùng một thời điểm, cơ chế Optimistic Concurrency Control (OCC) xử lý xung đột này như thế nào?*
- **Trả lời:** *OCC hoạt động theo nguyên tắc: Cả hai tiến trình đều ghi dữ liệu độc lập và cố gắng commit vào `_delta_log`. Tiến trình nào hoàn thành trước sẽ ghi thành công phiên bản tiếp theo (ví dụ version N). Tiến trình thứ hai khi cố gắng commit sẽ phát hiện phiên bản N đã tồn tại; Delta Lake sẽ tự động kiểm tra xem thay đổi của tiến trình thứ hai có xung đột với các tệp tin mà tiến trình thứ nhất vừa sửa hay không. Nếu không xung đột, Delta Lake cho phép tiến trình thứ hai tự động commit tiếp thành version N+1 mà không báo lỗi; nếu có xung đột trên cùng tệp dữ liệu, tiến trình thứ hai sẽ bị hủy và ném ngoại lệ `ConcurrentModificationException` để ứng dụng thử lại.*

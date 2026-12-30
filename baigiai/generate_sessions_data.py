# Helper generator for all 9 sessions (06 to 14)
import os

student_info = """**Thông tin sinh viên:**
- **Họ và tên:** Đinh Nguyễn Huyền Trang
- **MSSV:** 2403700115
- **Trường:** Đại học Quản lý và Công nghệ TPHCM

---
"""

sessions_content = {}

# ==========================================
# SESSION 06
# ==========================================
sessions_content["DinhNguyenHuyenTrang_session_06.md"] = {
    "title": "# BÀI GIẢI BÀI TẬP BUỔI 06\n## Chủ đề: Nhập dữ liệu từ EDW/RDBMS với Apache Sqoop & Apache Flume",
    "qa": [
        ("Câu 1: Phân biệt Batch Migration (Sqoop) và Streaming Collection (Flume)",
         "- **Batch Migration (Sqoop):** Là cơ chế di chuyển dữ liệu lớn theo lô định kỳ (theo giờ, ngày, tuần). Toàn bộ khối dữ liệu tại thời điểm trích xuất được nạp vào Big Data trong một tác vụ độc lập.\n  *Ví dụ:* Cuối ngày (23h59), hệ thống chạy Sqoop trích xuất toàn bộ bảng hóa đơn giao dịch bán lẻ (`customer_orders`) từ MariaDB sang HDFS/Hive để phục vụ báo cáo BI ngày hôm sau.\n"
         "- **Streaming Collection (Flume):** Là cơ chế thu thập dữ liệu dạng dòng liên tục theo thời gian thực (real-time/near real-time) ngay khi sự kiện phát sinh từ máy chủ.\n  *Ví dụ:* Thu thập tức thì các dòng web log, access log từ hàng chục máy chủ Web Nginx về Kafka/HDFS để giám sát bảo mật, phát hiện tấn công DDoS và phân tích hành vi clickstream của người dùng."),

        ("Câu 2: Bản chất của Apache Sqoop là Code Generator",
         "Apache Sqoop thực chất chỉ là một công cụ sinh mã (Code Generator) và thực thi dòng lệnh (CLI tool). Khi người dùng nhập lệnh `sqoop import`, Sqoop kết nối qua JDBC để đọc siêu dữ liệu (Metadata: tên cột, kiểu dữ liệu), tự động sinh ra mã nguồn Java (Java class) đại diện cho bảng dữ liệu, biên dịch thành file `.class`/`.jar` và gửi lên cụm Hadoop dưới dạng một Map-only Job (không có giai đoạn Reduce). Bản thân Sqoop không chạy ngầm như một daemon service; sau khi gửi xong job MapReduce, tiến trình Sqoop kết thúc và giải phóng hoàn toàn tài nguyên."),

        ("Câu 3: Vai trò của Source, Channel, Sink và cơ chế Transaction trong Flume",
         "- **Source:** Thành phần tiếp nhận các sự kiện (Events) từ nguồn ngoài (Netcat, Syslog, Exec, Spooling Directory...) và đẩy vào Channel.\n"
         "- **Channel:** Bộ đệm trung gian lưu giữ các sự kiện tạm thời cho đến khi Sink lấy ra tiêu thụ (Memory Channel hoặc File Channel).\n"
         "- **Sink:** Lấy sự kiện từ Channel và ghi vào đích lưu trữ (HDFS, Kafka, Logger, HBase...).\n"
         "- **Cơ chế Transaction hai pha:** Quá trình chuyển dữ liệu trong Flume được bọc trong giao dịch (Transaction). Source đẩy event vào Channel qua *write transaction*; Sink rút event khỏi Channel qua *read transaction*. Giao dịch chỉ được coi là thành công (commit) khi Sink ghi nhận dữ liệu đã được lưu trữ an toàn tại hệ thống đích (ví dụ: HDFS đã đóng khối dữ liệu). Nếu xảy ra lỗi mạng hoặc đích đến không phản hồi, transaction sẽ rollback và event vẫn nằm an toàn trong Channel để gửi lại, đảm bảo nguyên tắc toàn vẹn dữ liệu *At-least-once*."),

        ("Câu 4: So sánh Memory Channel và File Channel trong Flume",
         "- **Memory Channel:**\n"
         "  + *Ưu điểm:* Hiệu năng cực cao, độ trễ cực thấp (tính bằng mili-giây) do lưu trữ toàn bộ event trên bộ nhớ RAM.\n"
         "  + *Nhược điểm:* Dữ liệu bay hơi (không bền vững). Nếu máy chủ mất điện hoặc agent bị crash, toàn bộ event đang nằm trong RAM sẽ bị mất vĩnh viễn.\n"
         "- **File Channel:**\n"
         "  + *Ưu điểm:* An toàn dữ liệu tuyệt đối (Durability). Dữ liệu được ghi vào đĩa cứng qua cơ chế Write-Ahead Log (WAL), khởi động lại hệ thống dữ liệu vẫn được bảo toàn.\n"
         "  + *Nhược điểm:* Tốc độ chậm hơn nhiều và thông lượng thấp hơn do chi phí đọc/ghi I/O trên đĩa cứng."),

        ("Câu 5: Câu lệnh Sqoop import bảng customer_orders sang HDFS",
         "```bash\ndocker exec -it hadoop_sandbox sqoop import \\\n  --connect jdbc:mysql://mariadb_db/ecom_db \\\n  --username root \\\n  --password bigdata_secret \\\n  --table customer_orders \\\n  --target-dir /user/hadoop/orders\n```"),

        ("Câu 6: Câu lệnh Sqoop import giới hạn 1 Mapper",
         "```bash\ndocker exec -it hadoop_sandbox sqoop import \\\n  --connect jdbc:mysql://mariadb_db/ecom_db \\\n  --username root \\\n  --password bigdata_secret \\\n  --table customer_orders \\\n  --target-dir /user/hadoop/orders_single_mapper \\\n  -m 1\n```"),

        ("Câu 7: Hoàn thiện câu lệnh Sqoop Incremental Import theo chế độ append",
         "```bash\ndocker exec -it hadoop_sandbox sqoop import \\\n  --connect jdbc:mysql://mariadb_db/ecom_db \\\n  --username root \\\n  --password bigdata_secret \\\n  --table customer_orders \\\n  --target-dir /user/hadoop/orders_incremental \\\n  --incremental append \\\n  --check-column order_id \\\n  --last-value 100\n```"),

        ("Câu 8: Câu lệnh Sqoop import theo chế độ lastmodified",
         "```bash\ndocker exec -it hadoop_sandbox sqoop import \\\n  --connect jdbc:mysql://mariadb_db/ecom_db \\\n  --username root \\\n  --password bigdata_secret \\\n  --table customer_orders \\\n  --target-dir /user/hadoop/orders_lastmodified \\\n  --incremental lastmodified \\\n  --check-column created_at \\\n  --last-value \"2026-06-28 00:00:00\" \\\n  --append\n```"),

        ("Câu 9: Câu lệnh Sqoop export dữ liệu từ HDFS về MariaDB",
         "```bash\ndocker exec -it hadoop_sandbox sqoop export \\\n  --connect jdbc:mysql://mariadb_db/ecom_db \\\n  --username root \\\n  --password bigdata_secret \\\n  --table monthly_reports \\\n  --export-dir /user/hadoop/processed_reports\n```"),

        ("Câu 10: Câu lệnh Sqoop export sử dụng tham số --staging-table",
         "```bash\ndocker exec -it hadoop_sandbox sqoop export \\\n  --connect jdbc:mysql://mariadb_db/ecom_db \\\n  --username root \\\n  --password bigdata_secret \\\n  --table monthly_reports \\\n  --staging-table staging_monthly_reports \\\n  --clear-staging-table \\\n  --export-dir /user/hadoop/processed_reports\n```"),

        ("Câu 11: Cấu hình Flume Agent a1 (Netcat Source -> Memory Channel -> Logger Sink)",
         "```properties\n# Name the components on this agent\na1.sources = r1\na1.sinks = k1\na1.channels = c1\n\n# Describe/configure the source\na1.sources.r1.type = netcat\na1.sources.r1.bind = 0.0.0.0\na1.sources.r1.port = 44444\n\n# Describe the sink\na1.sinks.k1.type = logger\n\n# Use a channel which buffers events in memory\na1.channels.c1.type = memory\na1.channels.c1.capacity = 1000\na1.channels.c1.transactionCapacity = 100\n\n# Bind the source and sink to the channel\na1.sources.r1.channels = c1\na1.sinks.k1.channel = c1\n```"),

        ("Câu 12: Lệnh Docker khởi chạy Flume Agent",
         "```bash\ndocker exec -it flume_agent flume-ng agent \\\n  --conf /opt/flume/conf \\\n  --conf-file /opt/flume/conf/flume-netcat-logger.conf \\\n  --name a1 \\\n  -Dflume.root.logger=INFO,console\n```"),

        ("Câu 13: Gửi thông điệp 'Hello Big Data' qua Netcat và log kết quả",
         "```bash\n# Lệnh gửi dữ liệu bằng nc (netcat):\necho \"Hello Big Data\" | nc localhost 44444\n\n# Kết quả log ghi nhận từ màn hình Flume Console:\n# 2026-08-27 22:45:00,123 INFO sink.LoggerSink: Event: { headers:{} body: 48 65 6C 6C 6F 20 42 69 67 20 44 61 74 61 Hello Big Data }\n```"),

        ("Câu 14: Cấu hình thay đổi Sink từ Logger sang HDFS Sink",
         "```properties\n# Cấu hình HDFS Sink cho Flume Agent a1\na1.sinks.k1.type = hdfs\na1.sinks.k1.hdfs.path = hdfs://namenode:9000/user/flume/events/%Y-%m-%d/\na1.sinks.k1.hdfs.filePrefix = events-\na1.sinks.k1.hdfs.fileType = DataStream\na1.sinks.k1.hdfs.writeFormat = Text\na1.sinks.k1.hdfs.rollInterval = 60\na1.sinks.k1.hdfs.rollSize = 1048576\na1.sinks.k1.hdfs.rollCount = 0\na1.sinks.k1.hdfs.useLocalTimeStamp = true\n```"),

        ("Câu 15: Phân tích rủi ro số lượng Mappers quá lớn và giải pháp kiểm soát tải",
         "- **Rủi ro:** Khi đặt `-m 40`, Sqoop sẽ mở đồng thời 40 kết nối độc lập truy vấn song song vào MariaDB/MySQL. Điều này làm cạn kiệt Connection Pool của cơ sở dữ liệu (Connection Pool Exhaustion), đẩy CPU và Disk I/O của Production DB lên 100%, gây nghẽn mạch (bottleneck) khiến các giao dịch của khách hàng bị timeout hoặc treo hệ thống.\n"
         "- **Giải pháp kiểm soát tải:**\n"
         "  1. Giới hạn số mapper ở mức an toàn (thường là `-m 2` đến `-m 4`).\n"
         "  2. Thực hiện trích xuất từ **Read-Replica** (máy chủ nhân bản chuyên phục vụ đọc) thay vì truy vấn trực tiếp vào Master DB.\n"
         "  3. Lên lịch chạy vào ban đêm hoặc khung giờ thấp điểm (off-peak hours)."),

        ("Câu 16: Phân tích tính khả thi của Incremental Import khi bảng thiếu khóa chính và timestamp",
         "- **Kết luận:** **KHÔNG THỂ** thực hiện Incremental Import trực tiếp bằng Sqoop cho bảng này.\n"
         "- **Lý do:** Sqoop thực hiện cơ chế tăng trưởng dựa trên 2 tiêu chí:\n"
         "  + Chế độ `append`: Cần một cột số tự tăng (ID) để xác định điểm biên (`--last-value`).\n"
         "  + Chế độ `lastmodified`: Cần cột thời gian cập nhật (`timestamp`/`datetime`) để so sánh thời điểm thay đổi.\n"
         "- **Giải pháp:** Nếu không thể sửa cấu trúc bảng gốc để thêm 2 cột trên, doanh nghiệp bắt buộc phải thực hiện Full Import toàn bộ bảng định kỳ, sau đó sử dụng Apache Spark hoặc Apache Hive ở tầng Big Data để thực hiện đối chiếu và khử trùng lặp (Deduplication)."),

        ("Câu 17: Phân tích hiện tượng mất dữ liệu của Memory Channel với log giao dịch tài chính",
         "- **Hiện tượng:** Memory Channel lưu các Event hoàn toàn trên RAM. Khi cúp điện đột ngột hoặc tiến trình Agent bị tắt cưỡng bức (Kill/OOM), các event đang chờ trong Channel sẽ bị mất sạch.\n"
         "- **Đánh giá:** Với dữ liệu log giao dịch tài chính thanh toán, việc chọn Memory Channel là **HOÀN TOÀN KHÔNG CHẤP NHẬN ĐƯỢC** do vi phạm tính toàn vẹn và yêu cầu kiểm toán tài chính (Compliance & Audit).\n"
         "- **Khuyến nghị:** Bắt buộc phải sử dụng **File Channel** hoặc chuyển sang kiến trúc tích hợp **Kafka Channel/Kafka Broker** để đảm bảo tính bền vững (Durability)."),

        ("Câu 18: Cơ chế Fault Tolerance của Flume khi HDFS bị ngắt kết nối",
         "Khi kết nối mạng giữa Flume Agent và HDFS bị ngắt, Flume Sink không thể gửi dữ liệu và không thể hoàn tất giao dịch ghi (Write transaction fail). Ngay lập tức, transaction được rollback và các sự kiện vẫn được giữ an toàn trong Channel. Lúc này:\n"
         "1. Sink sẽ chuyển sang cơ chế thử lại định kỳ (Exponential backoff retry).\n"
         "2. Nếu Channel đạt ngưỡng dung lượng tối đa (Capacity threshold), Source sẽ tự động tạm dừng nhận thêm dữ liệu mới từ nguồn (cơ chế tự nhiên Backpressure).\n"
         "3. Khi mạng HDFS phục hồi, Sink tiếp tục lấy dữ liệu từ Channel ghi vào HDFS mà không làm mất mát bất kỳ sự kiện nào."),

        ("Câu 19: Phản biện đề xuất dùng Script Python + Sqoop mỗi 5 phút để thu thập log",
         "Đề xuất này có 2 điểm yếu kỹ thuật nghiêm trọng:\n"
         "1. **Chi phí khởi tạo MapReduce khổng lồ (High Overhead & Latency):** Mỗi lần chạy Sqoop import là một lần Hadoop phải khởi tạo và phân bổ tài nguyên cho JVM MapReduce Job, mất từ 15 đến 30 giây chỉ để khởi động. Chạy mỗi 5 phút sẽ làm cạn kiệt tài nguyên YARN và gây lãng phí lớn.\n"
         "2. **Xử lý tệp log đang mở và log rotation rất kém:** File log web server thường được ghi liên tục và xoay file (logrotate). Sqoop không được thiết kế để đọc file đang ghi dở, dễ dẫn đến lỗi khóa tệp (file lock), đọc dữ liệu bị cắt cụt (truncated) hoặc trùng lặp bản ghi. Trong khi đó, Flume (với Taildir Source) được tối ưu riêng để đọc file log theo thời gian thực và tự xử lý xoay file hoàn hảo."),

        ("Câu 20: Đánh giá tính khả thi: Thu thập dữ liệu MXH thời gian thực",
         "- **Khuyến nghị:** Doanh nghiệp nên chọn **Apache Flume** (hoặc kiến trúc Flume tích hợp Kafka/Spark Streaming).\n"
         "- **Lý do:**\n"
         "  + Dữ liệu mạng xã hội (bình luận, hashtag, phản ứng) phát sinh dạng dòng liên tục (Streaming) và phi cấu trúc (text, video, ảnh). Flume được thiết kế chuyên biệt cho streaming ingestion với độ trễ dưới 1 giây, cho phép phát hiện khủng hoảng truyền thông hoặc xu hướng tức thì.\n"
         "  + Apache Sqoop chỉ được thiết kế cho dữ liệu có cấu trúc dạng bảng từ RDBMS và chạy theo lô (Batch), hoàn toàn không hỗ trợ kết nối streaming API mạng xã hội.")
    ]
}

# ==========================================
# SESSION 07
# ==========================================
sessions_content["DinhNguyenHuyenTrang_session_07.md"] = {
    "title": "# BÀI GIẢI BÀI TẬP BUỔI 07\n## Chủ đề: Nhập dữ liệu trên Public Cloud (AWS Glue & Azure Data Factory) & Kiến trúc Lakehouse",
    "qa": [
        ("Câu 1: Khái niệm Cloud-Native Ingestion và 2 điểm khác biệt vận hành so với On-Premise",
         "- **Cloud-Native Ingestion:** Là phương pháp tiếp nhận và xử lý luồng dữ liệu được thiết kế tối ưu trên nền tảng điện toán đám mây, tận dụng tính chất không máy chủ (Serverless), khả năng mở rộng tự động (Elastic Auto-scaling), và cơ chế trả phí theo lượng sử dụng thực tế (Pay-as-you-go).\n"
         "- **2 điểm khác biệt lớn nhất về mặt vận hành so với Sqoop (On-Premise):**\n"
         "  1. *Không cần quản lý hạ tầng (Zero Server Management):* Không cần bảo trì, cài đặt phần cứng máy chủ vật lý hay cấu hình cluster Hadoop/YARN phức tạp; nhà cung cấp cloud tự động cấp phát tài nguyên khi job chạy.\n"
         "  2. *Tách biệt hoàn toàn Lưu trữ & Tính toán (Decoupled Storage & Compute):* Dữ liệu nạp trực tiếp vào Cloud Object Storage (S3/ADLS) độc lập với cụm tính toán (AWS Glue/ADF), cho phép nâng cấp hoặc dừng tính toán mà không ảnh hưởng đến an toàn dữ liệu."),

        ("Câu 2: AWS Glue Data Catalog và tầm quan trọng của quản lý Metadata tập trung",
         "- **AWS Glue Data Catalog:** Là một kho lưu trữ siêu dữ liệu (Metadata Repository) tập trung, tương thích với Apache Hive Metastore, đóng vai trò như một danh mục quản trị thông tin (schema, kiểu dữ liệu, đường dẫn phân vùng partitions) của toàn bộ các tập dữ liệu trên Cloud.\n"
         "- **Tầm quan trọng:**\n"
         "  + Giúp các công cụ truy vấn khác nhau (Amazon Athena, Amazon EMR, Redshift Spectrum, Spark) có thể đọc hiểu chung một định dạng bảng và vị trí dữ liệu mà không cần định nghĩa lại cấu trúc.\n"
         "  + Hỗ trợ các trình thu thập thông tin tự động (Glue Crawlers) tự động phát hiện thay đổi cấu trúc bảng (Schema Discovery) và cập nhật phân vùng mới."),

        ("Câu 3: Vai trò của Linked Services, Datasets, Pipelines trong Azure Data Factory",
         "- **Linked Services:** Đóng vai trò như một chuỗi kết nối (Connection String), xác định thông tin xác thực để kết nối tới nguồn hoặc đích dữ liệu (vd: Azure Blob, SQL Server, REST API).\n"
         "- **Datasets:** Đại diện cho cấu trúc dữ liệu cụ thể trỏ tới vị trí bên trong Linked Service (vd: một bảng trong SQL Server, một thư mục chứa file Parquet trên Blob Storage).\n"
         "- **Pipelines:** Là luồng điều phối công việc logic (Workflow Orchestration) chứa tập hợp các hoạt động (Activities như Copy Data, Data Flow, Databricks Notebook) thực hiện biến đổi và di chuyển dữ liệu từ Dataset nguồn sang Dataset đích.\n"
         "- **Mối liên kết:** Pipeline sử dụng Datasets $\rightarrow$ Datasets trỏ tới Linked Services $\rightarrow$ Linked Services kết nối trực tiếp tới nguồn dữ liệu vật lý."),

        ("Câu 4: Kiến trúc Data Lakehouse và vai trò của Delta Lake / Apache Iceberg",
         "- **Data Lakehouse:** Là kiến trúc kết hợp các đặc tính ưu việt nhất của Data Warehouse (giao dịch ACID, quản lý schema, tốc độ truy vấn cao) và Data Lake (lưu trữ tệp thô đa định dạng, dung lượng vô hạn, chi phí cực rẻ).\n"
         "- **Cơ chế hoạt động của Delta Lake / Iceberg:**\n"
         "  + Bổ sung một **Lớp Siêu dữ liệu & Nhật ký giao dịch (Transaction Log / Delta Log)** dạng ACID nằm ngay bên trên các tệp Parquet lưu trữ trên Cloud Storage.\n"
         "  + Sử dụng giao thức xác thực hai pha (Two-phase commit) và cơ chế ghi độc lập (Optimistic Concurrency Control) để đảm bảo dữ liệu ghi vào không bị xung đột, hỗ trợ cập nhật/xóa (UPDATE/DELETE), và ngăn chặn dữ liệu rác mà không cần phải mua các hệ thống Data Warehouse phần cứng đắt đỏ."),

        ("Câu 5: Cấu hình Linked Service trong Azure Data Factory",
         "```json\n{\n    \"name\": \"AzureBlobStorageLinkedService\",\n    \"properties\": {\n        \"type\": \"AzureBlobStorage\",\n        \"typeProperties\": {\n            \"connectionString\": \"DefaultEndpointsProtocol=https;AccountName=mystorageaccount;AccountKey=MySecretKey123456789==;EndpointSuffix=core.windows.net\"\n        }\n    }\n}\n```"),

        ("Câu 6: Mã PySpark ghi DataFrame dưới định dạng Delta Lake",
         "```python\n# Ghi dữ liệu dạng Delta Lake vào Amazon S3\ndf.write \\\n  .format(\"delta\") \\\n  .mode(\"overwrite\") \\\n  .save(\"s3a://my-bucket/delta/taxi_data\")\n```"),

        ("Câu 7: Truy vấn lịch sử thay đổi (Time Travel) trong Delta Lake",
         "```sql\n-- Truy vấn đọc bảng taxi_data tại phiên bản 5\nSELECT * FROM taxi_data VERSION AS OF 5;\n-- Hoặc theo thời gian:\n-- SELECT * FROM taxi_data FOR SYSTEM_TIME AS OF '2026-06-28 10:00:00';\n```"),

        ("Câu 8: Thiết kế sơ đồ luồng dữ liệu (Data Flow Pipeline) trên AWS",
         "```\n[ Amazon S3 (Raw CSV Files) ]\n              │\n              ▼ (S3 Event Notification / CloudWatch)\n[ AWS Glue Trigger (On-Demand / Schedule / Event) ]\n              │\n              ▼\n[ AWS Glue Job (Serverless PySpark) ]\n   ├── Đọc CSV & Ép kiểu dữ liệu (Schema Validation)\n   ├── Loại bỏ dữ liệu Null / Nhiễu (Data Cleaning)\n   └── Chuyển đổi định dạng sang Columnar Parquet\n              │\n              ▼ (Write via Delta Lake Protocol)\n[ Amazon S3 (Delta Lakehouse Table: s3://my-bucket/delta/taxi_data) ]\n              │\n              ▼ (Sync Metadata)\n[ AWS Glue Data Catalog ] ──► [ Truy vấn nhanh bằng Amazon Athena / EMR / Power BI ]\n```"),

        ("Câu 9: Trade-off giữa Serverless ETL (AWS Glue) và Tự dựng cụm Spark trên EC2",
         "- **AWS Glue (Serverless ETL):**\n"
         "  + *Ưu điểm:* Không mất công quản trị, tự động bật tắt và co giãn node, chỉ trả tiền theo số phút chạy thực tế (DPU-hour).\n"
         "  + *Nhược điểm:* Đắt đỏ nếu job chạy liên tục 24/7; thời gian khởi động ấm (warm-up time) mất khoảng 1-3 phút.\n"
         "- **Tự dựng cụm Spark trên EC2:**\n"
         "  + *Ưu điểm:* Tùy biến sâu về cấu hình phần cứng, tiết kiệm chi phí nếu hệ thống có tải ổn định và chạy liên tục cả ngày (sử dụng Reserved Instances/Spot Instances).\n"
         "  + *Nhược điểm:* Tốn chi phí nhân sự Data Engineer và DevOps bảo trì, vá lỗi hệ điều hành và tự quản lý scale.\n"
         "- **Khuyến nghị chọn AWS Glue:** Khi doanh nghiệp có các pipeline chạy theo lịch định kỳ (vd: vài tiếng/lần hoặc mỗi ngày 1 lần), đội ngũ kỹ thuật tinh gọn, muốn triển khai nhanh và tối ưu chi phí hạ tầng nhàn rỗi."),

        ("Câu 10: Vai trò Integration Runtime (IR) và Self-hosted IR trong Azure Data Factory",
         "- **Integration Runtime (IR):** Là hạ tầng máy tính (Compute Infrastructure) mà ADF sử dụng để cung cấp năng lực tích hợp và chuyển đổi dữ liệu qua các môi trường mạng.\n"
         "- **Self-hosted IR:** Khi cơ sở dữ liệu nằm trong mạng On-Premise nội bộ hoặc mạng riêng ảo (VPC), Azure IR công cộng không thể truy cập qua tường lửa doanh nghiệp vì lý do bảo mật. Bắt buộc phải cài đặt **Self-hosted Integration Runtime** lên một máy chủ nội bộ để làm cầu nối trung gian bảo mật (mở kết nối từ trong mạng ra ngoài Azure mà không cần mở cổng port inbound trên tường lửa)."),

        ("Câu 11: Schema Evolution và Schema Enforcement trong Delta Lake",
         "- **Schema Enforcement (Bảo vệ cấu trúc):** Hoạt động như người gác cổng. Khi ghi dữ liệu vào bảng, nếu dữ liệu mới có thêm cột lạ hoặc sai kiểu dữ liệu, Delta Lake sẽ từ chối ghi và báo lỗi (`AnalysisException`), ngăn ngừa dữ liệu rác làm hỏng bảng.\n"
         "- **Schema Evolution (Tiến hóa lược đồ):** Khi doanh nghiệp chủ động muốn bổ sung cột mới vào bảng, chỉ cần bật tùy chọn `.option(\"mergeSchema\", \"true\")` khi ghi. Delta Lake sẽ tự động cập nhật Transaction Log để nhận diện cột mới cho các bản ghi tiếp theo mà không làm ảnh hưởng các bản ghi cũ."),

        ("Câu 12: So sánh Delta Lake, Apache Iceberg và Apache Hudi",
         "- **Delta Lake:** Tối ưu hóa sâu nhất cho hệ sinh thái **Apache Spark & Databricks**, độ hoàn thiện cao, cộng đồng lớn, hỗ trợ ACID và Time Travel hoàn hảo.\n"
         "- **Apache Iceberg:** Được thiết kế tối ưu cho khả năng **đa nền tảng độc lập (Multi-Engine)**, tương thích xuất sắc với Trino, Presto, Flink, Spark, Snowflake; quản lý partition dạng ẩn (Hidden Partitioning) siêu việt.\n"
         "- **Apache Hudi:** Tối ưu hóa xuất sắc cho các tác vụ **Streaming Ingestion với độ trễ thấp**, hỗ trợ cơ chế Merge-on-Read và Copy-on-Write mạnh mẽ cho các bài toán cập nhật dữ liệu nhanh (CDC - Change Data Capture)."),

        ("Câu 13: Hiện tượng Small File Problem và giải pháp Delta Lake OPTIMIZE",
         "- **Tác động của Small File Problem:** Gửi dữ liệu liên tục từ hàng ngàn máy POS tạo ra hàng triệu file CSV vài KB. Khi truy vấn, NameNode/S3 phải mở và đóng hàng triệu file I/O, tạo overhead khổng lồ trên Metadata khiến tốc độ truy vấn bị chậm đi hàng chục lần.\n"
         "- **Giải pháp Delta Lake:**\n"
         "  + Sử dụng lệnh **`OPTIMIZE`** (Compaction) để gom hàng ngàn file nhỏ thành các file lớn chuẩn kích thước tối ưu (thường là 128MB - 1GB).\n"
         "  + Kết hợp **`Z-ORDER BY (column)`** để sắp xếp lại các khối dữ liệu, cho phép bỏ qua (Data Skipping) các file không chứa dữ liệu cần tìm."),

        ("Câu 14: Phản biện: Data Lakehouse có thay thế hoàn toàn Data Warehouse không?",
         "Nhận định đó là phiến diện. Data Warehouse truyền thống (như Snowflake, Google BigQuery, Teradata) vẫn vượt trội ở 2 điểm cốt lõi:\n"
         "1. **Bảo mật phân quyền chi tiết (Fine-grained Governance & Security):** Hỗ trợ phân quyền cấp độ dòng, cấp độ cột (Row-level / Column-level Security), mặt nạ dữ liệu (Data Masking) và kiểm soát truy cập cực kỳ nghiêm ngặt chuẩn tài chính.\n"
         "2. **Tối ưu hóa truy vấn tức thời cho BI (Sub-second Query Latency & Concurrency):** Data Warehouse có các bộ tối ưu hóa truy vấn nội bộ (Query Optimizer) và bộ đệm tầng cao, phục vụ hàng ngàn người dùng BI truy vấn đồng thời với độ trễ dưới 1 giây, điều mà Data Lakehouse chạy trên file storage vẫn gặp nhiều hạn chế."),

        ("Câu 15: Giá trị của tính năng Time Travel trong Machine Learning và Kiểm toán tài chính",
         "- **Trong Machine Learning:** Giải quyết bài toán tái lập mô hình (Reproducibility). Khi một mô hình AI cho kết quả sai lệch, Data Scientist có thể dùng Time Travel để lấy lại chính xác 100% tập dữ liệu tại thời điểm huấn luyện của tháng trước để kiểm tra lỗi.\n"
         "- **Trong Kiểm toán tài chính:** Cho phép đối soát số liệu lịch sử. Kiểm toán viên có thể truy vấn lại bảng tài chính đúng vào ngày 31/12 của năm trước mà không sợ dữ liệu bị ghi đè hay chỉnh sửa gian lận."),

        ("Câu 16: Phân tích chi phí ẩn khi dùng AWS Glue và S3",
         "Ngoài chi phí tính toán Glue DPU-Hour, doanh nghiệp phải trả thêm các chi phí ẩn:\n"
         "1. **Chi phí yêu cầu S3 API (API Request Fees):** Các lệnh `LIST`, `GET`, `PUT` đối với hàng triệu file nhỏ có thể tốn hàng trăm USD/tháng.\n"
         "2. **Chi phí truyền dữ liệu liên vùng (Data Egress / Cross-AZ Data Transfer):** Nếu Glue Job chạy ở một Availability Zone và S3 bucket nằm ở vùng khác, cước phí truyền mạng sẽ tăng vọt.\n"
         "3. **Chi phí lưu trữ siêu dữ liệu AWS Glue Data Catalog:** Vượt quá 1 triệu đối tượng sẽ bị tính phí lưu trữ và truy vấn metadata."),

        ("Câu 17: Cơ chế đảm bảo ACID của Delta Lake qua Transaction Log",
         "Mọi thao tác ghi/sửa/xóa trên Delta Lake đều không ghi đè trực tiếp mà tạo ra một tệp log commit mới (`_delta_log/00000X.json`). Sử dụng cơ chế kiểm soát tương tranh lạc quan (**Optimistic Concurrency Control - OCC**):\n"
         "- Luồng ghi ghi các file Parquet mới và chuẩn bị commit.\n"
         "- Khi commit, hệ thống kiểm tra xem có xung đột với phiên bản trước đó không. Nếu không xung đột, commit thành công.\n"
         "- Người đọc chỉ đọc các bản ghi đã commit thành công thông qua tệp log mới nhất, hoàn toàn cô lập (Isolation) với các luồng đang ghi."),

        ("Câu 18: So sánh Azure Data Factory (ADF) và Azure Databricks",
         "- **Azure Data Factory (ADF):** Là công cụ điều phối luồng (Orchestrator). Phù hợp cho việc kết nối đa dạng hơn 100 nguồn dữ liệu, kéo thả trực quan (Low-code), lên lịch chạy pipeline và di chuyển dữ liệu lớn (ELT data movement).\n"
         "- **Azure Databricks:** Là nền tảng phân tích và tính toán mạnh mẽ (Compute Engine). Phù hợp cho các kỹ sư dữ liệu viết code PySpark/Scala phức tạp, làm sạch sâu, xử lý thuật toán Machine Learning và xây dựng Data Lakehouse."),

        ("Câu 19: Rủi ro Vendor Lock-in và giải pháp Multi-Cloud",
         "- **Rủi ro:** Khi sử dụng các dịch vụ độc quyền (như cấu hình ADF hay AWS Glue Studio), mã nguồn bị phụ thuộc vào cloud đó, khó chuyển đổi khi nhà cung cấp tăng giá.\n"
         "- **Giải pháp Multi-Cloud:**\n"
         "  1. Lưu trữ dữ liệu bằng các chuẩn định dạng mở (Open Table Formats) như **Parquet, Delta Lake, Apache Iceberg**.\n"
         "  2. Viết mã logic biến đổi bằng **PySpark / dbt (Data Build Tool)** thuần túy thay vì dùng các tính năng kéo thả độc quyền.\n"
         "  3. Sử dụng công cụ điều phối độc lập mã nguồn mở như **Apache Airflow** để điều khiển pipeline trên bất kỳ đám mây nào."),

        ("Câu 20: Tư vấn kiến trúc Lakehouse tối giản với ngân sách 500 USD/tháng",
         "- **Kiến trúc đề xuất:**\n"
         "  1. **Lưu trữ:** Amazon S3 Standard kết hợp định dạng **Delta Lake** (chi phí khoảng $23/TB/tháng, chỉ tốn khoảng $30-$50 cho dung lượng dữ liệu nhỏ).\n"
         "  2. **Ingestion & Transform:** Sử dụng **AWS Glue Python Shell Jobs** hoặc **AWS Lambda** (cho dữ liệu nhỏ) thay vì bật cụm Spark lớn, hoặc chạy Spark trên **AWS EMR Serverless** chạy theo lịch định kỳ (chi phí dưới $200/tháng).\n"
         "  3. **Truy vấn & Báo cáo:** Sử dụng **Amazon Athena** (truy vấn Serverless không tốn tiền duy trì, chỉ $5/TB dữ liệu quét) kết nối tới Power BI/Metabase.\n"
         "- **Tổng chi phí:** Khoảng 250 - 350 USD/tháng, nằm trong ngân sách 500 USD mà vẫn đảm bảo tính an toàn dữ liệu và kiến trúc Lakehouse hiện đại.")
    ]
}

# Write out session 6 and 7 first
print("Ready to process more sessions...")

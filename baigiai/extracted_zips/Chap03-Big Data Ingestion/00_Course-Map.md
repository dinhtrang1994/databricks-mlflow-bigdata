# Course Map — Chap03: Big Data Ingestion

Dưới đây là lộ trình chi tiết phân bổ đề cương Chương 3 thành 4 buổi học (từ Buổi 6 đến Buổi 9) theo mô hình AI-First dành cho sinh viên ngành Kinh tế, bám sát các mục tiêu học tập (CLOs) từ file đề cương gốc:

## Mục tiêu học tập (CLOs)
1. **CLO 1**: Sử dụng Sqoop, Flume và NiFi để thu thập dữ liệu vào Big Data.
2. **CLO 2**: Thiết kế pipeline ingestion trên cloud (AWS/Azure) theo kiến trúc Lakehouse.
3. **CLO 3**: Xây dựng producer/consumer và quản lý topic trên Apache Kafka.

---

## Bảng phân bổ lộ trình (Buổi 6 - Buổi 9)

| Buổi | Chủ đề (Ghi rõ Unit, từ Mục số... đến Mục số...) | CLOs | Tự học ở nhà (giờ) | Hình thức kiểm tra trên lớp | Phụ trợ cần thiết | Ghi chú phân bổ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **6** | **[Unit 1: Mục 1.1 - 1.3]** Nhập dữ liệu từ EDW/RDBMS với Apache Sqoop & Apache Flume | CLO 1 | ~4.5 giờ | Vấn đáp nhanh phân biệt Batch (Sqoop) vs Stream (Flume) + Demo Docker Lab 1 (MariaDB sang HDFS) và Lab 2 (Thu thập log bằng Flume). | Linux CLI cơ bản, truy vấn SQL cơ bản, khái niệm Data Warehouse. | Nhập dữ liệu kiểu cũ từ các nguồn lưu trữ truyền thống (RDBMS, Log files) vào Hadoop HDFS. |
| **7** | **[Unit 2: Mục 2.1 - 2.3]** Nhập dữ liệu trên Public Cloud (AWS Glue & Azure Data Factory) & Kiến trúc Lakehouse | CLO 2 | ~5 giờ | Thảo luận tình huống thực tế (mini-case study) thiết kế kiến trúc Cloud-Native và lựa chọn công cụ AWS vs Azure + So sánh Delta Lake/Iceberg. | Định nghĩa Cloud Computing (IaaS/PaaS/SaaS), ACID Transactions trong DB. | Ingest dữ liệu trực tiếp vào các định dạng bảng mở của Lakehouse trên Cloud (AWS S3/Glue, Azure ADF). |
| **8** | **[Unit 3: Mục 3.1 - 3.7]** Pipeline xử lý dữ liệu low-code bằng Apache NiFi | CLO 1 | ~5.5 giờ | Vẽ luồng xử lý và cấu hình Back Pressure trực tiếp trên NiFi Canvas + Vấn đáp nhóm về tính năng NiFi 2.x, bảo mật và kết nối Hadoop HDFS. | Khái niệm kiến trúc hướng sự kiện (Event-driven Architecture), cách đọc luồng sơ đồ data flow. | Gộp toàn bộ lý thuyết và labs của NiFi (từ cơ bản UI, Processors đến nâng cao như Process Groups và Hadoop Integration) vào 1 buổi thực hành GUI trực quan. |
| **9** | **[Unit 4: Mục 4.1 - 4.2]** Nhập dữ liệu streaming thời gian thực với Apache Kafka & Flafka | CLO 3 | ~5.5 giờ | Vẽ sơ đồ phân bổ Consumer Group và partition trong Broker + Demo gửi tin nhắn stream từ Flume sang Kafka (Flafka). | Mô hình Pub/Sub (Publish/Subscribe), cơ chế hàng đợi (queue) tin nhắn. | Xây dựng streaming ingestion pipeline hoàn chỉnh bằng Kafka kết hợp Flume. |

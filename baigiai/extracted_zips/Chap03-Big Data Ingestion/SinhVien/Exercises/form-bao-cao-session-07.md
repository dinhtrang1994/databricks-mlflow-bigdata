# BÁO CÁO BÀI TẬP BUỔI 07
**Môn học:** Big Data Ingestion
**Họ và tên sinh viên:** [Điền họ và tên]
**Mã số sinh viên (MSSV):** [Điền MSSV]
**Lớp/Nhóm:** [Điền Lớp/Nhóm]

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Giải thích khái niệm "Cloud-Native Ingestion" và nêu 2 điểm khác biệt lớn nhất về mặt vận hành so với các công cụ Ingestion truyền thống tự cài đặt (On-Premise) như Apache Sqoop.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 2:** *(R/U)* Trình bày định nghĩa và vai trò của AWS Glue Catalog. Tại sao việc quản lý siêu dữ liệu (Metadata) tập trung lại quan trọng trong một hệ thống Data Lake trên đám mây?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 3:** *(R/U)* Trong dịch vụ Azure Data Factory (ADF), hãy giải thích vai trò của 3 thành phần cốt lõi: Linked Services, Datasets, và Pipelines. Các thành phần này liên kết với nhau như thế nào?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 4:** *(R/U)* Kiến trúc Data Lakehouse là gì? Hãy giải thích làm thế nào mà các định dạng bảng mở như Delta Lake hoặc Apache Iceberg giúp mang lại các tính chất giao dịch ACID của Data Warehouse đặt lên trên nền t trữ giá rẻ của Data Lake.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết một đoạn mã cấu hình JSON giả lập định nghĩa một **Linked Service** trong Azure Data Factory để kết nối tới tài khoản Azure Blob Storage.
- **Đoạn mã JSON cấu hình:**
```json
// Hoàn thiện mã cấu hình ở đây
```

**Câu 6:** *(Ap)* Viết mã script Python (sử dụng thư viện PySpark) để ghi một Spark DataFrame vào thư mục lưu trữ dưới định dạng bảng **Delta Lake** trên Cloud Storage.
- **Mã nguồn Python:**
```python
# Viết mã nguồn của bạn ở đây
```

**Câu 7:** *(Ap)* Viết mã SQL để thực hiện truy vấn lịch sử thay đổi (Time Travel) trong Delta Lake, cho phép đọc dữ liệu của bảng tại một phiên bản (Version) cũ (ví dụ phiên bản số 5).
- **Câu lệnh SQL:**
```sql
-- Viết câu lệnh của bạn ở đây
```

**Câu 8:** *(Ap)* Thiết kế sơ đồ luồng dữ liệu (Data Flow) dạng văn bản hoặc ký hiệu thể hiện đường ống di chuyển dữ liệu từ S3 sang Lakehouse.
- **Sơ đồ thiết kế:**
[Vẽ sơ đồ bằng văn bản hoặc dán hình ảnh tại đây]

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 9:** *(An/Ev)* Phân tích sự đánh đổi (trade-off) về mặt chi phí và hiệu năng khi chọn giữa: (1) Sử dụng dịch vụ ETL không máy chủ (AWS Glue) và (2) Tự dựng cụm máy chủ ảo EC2 chạy Spark.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 10:** *(An/Ev)* Trong Azure Data Factory, cơ chế "Integration Runtime" (IR) đóng vai trò gì? Tại sao phải dùng "Self-hosted IR" khi lấy dữ liệu từ On-Premise SQL Server lên Azure Cloud?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 11:** *(An/Ev)* Giải thích khái niệm "Schema Evolution" (Tiến hóa lược đồ) trong Delta Lake. Làm thế nào hệ thống ngăn chặn việc ghi dữ liệu bị sai lệch cấu trúc?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 12:** *(An/Ev)* Phân tích sự khác biệt về mục đích sử dụng và các tính năng chính giữa 3 định dạng bảng mở phổ biến: Delta Lake, Apache Iceberg, và Apache Hudi.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 13:** *(An/Ev)* Hiện tượng "Small File Problem" sẽ ảnh hưởng đến hiệu năng truy vấn như thế nào? Delta Lake giải quyết vấn đề này bằng tính năng gì?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 14:** *(An/Ev)* Phản biện nhận định: "Với sự ra đời của Data Lakehouse, doanh nghiệp hoàn toàn không cần xây dựng hệ thống Data Warehouse đắt đỏ nữa."
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 15:** *(An/Ev)* Tại sao tính năng "Time Travel" của Delta Lake lại cực kỳ có giá trị trong các ứng dụng máy học (Machine Learning) và kiểm toán tài chính?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 16:** *(An/Ev)* Ngoài chi phí tính toán của Glue, doanh nghiệp cần lưu ý đến các loại chi phí nào khác phát sinh từ phía S3 và mạng khi chạy Glue Job?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 17:** *(An/Ev)* Giải thích cơ chế "ACID Transactions" được đảm bảo trong Delta Lake như thế nào khi có nhiều ứng dụng cùng lúc ghi và đọc dữ liệu.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 18:** *(An/Ev)* So sánh sự khác nhau về mặt ứng dụng giữa Azure Data Factory (Orchestration) và Azure Databricks (Computation).
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 19:** *(An/Ev)* Đánh giá rủi ro "Vendor Lock-in" khi sử dụng các công cụ ETL độc quyền của hãng Cloud. Đề xuất giải pháp thiết kế pipeline để dịch chuyển Multi-Cloud.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 20:** *(An/Ev)* Tư vấn phương án thiết kế Data Lakehouse tối giản trên Cloud cho một startup tài chính với ngân sách khoảng 500 USD/tháng.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
[Dán đánh giá vào đây]

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** [Dán câu hỏi của AI]
  - **Trả lời:** [Viết câu trả lời của bạn]

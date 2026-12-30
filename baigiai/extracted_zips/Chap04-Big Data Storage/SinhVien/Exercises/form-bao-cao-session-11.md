# BÁO CÁO BÀI TẬP BUỔI 11
**Môn học:** Big Data Storage
**Họ và tên sinh viên:** [Điền họ và tên]
**Mã số sinh viên (MSSV):** [Điền MSSV]
**Lớp/Nhóm:** [Điền Lớp/Nhóm]

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Phân biệt sự khác nhau cốt lõi giữa mô hình giao dịch ACID (của RDBMS) và mô hình tính chất BASE (của NoSQL). Tại sao NoSQL lại chấp nhận tính chất "Nhất quán cuối cùng" (Eventual Consistency)?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 2:** *(R/U)* Định lý CAP phát biểu gì về 3 yếu tố: Consistency, Availability, và Partition Tolerance? Tại sao một hệ thống cơ sở dữ liệu lớn phân tán bắt buộc phải thiết kế theo hướng chọn CP hoặc AP mà không thể có cả hai?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 3:** *(R/U)* Trình bày sự khác biệt về mặt kiến trúc phân tán giữa Apache HBase (kiến trúc Master-Slave) và Apache Cassandra (kiến trúc Peer-to-Peer / phi tập trung). Hệ thống nào sẽ không có điểm lỗi duy nhất (No Single Point of Failure)?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 4:** *(R/U)* Giải thích khái niệm "Column Family" trong cơ sở dữ liệu hướng cột. Làm thế nào mà một dòng (Row) trong HBase hoặc Cassandra có thể chứa hàng triệu cột mà không làm ảnh hưởng đến hiệu năng lưu trữ và truy vấn như RDBMS?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết lệnh Docker để khởi chạy một container Cassandra bản 4.1 và đặt tên container là `cassandra_db`, ánh xạ cổng giao tiếp 9042 ra ngoài máy chủ.
- **Lệnh Docker:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 6:** *(Ap)* Viết câu lệnh CQL (Cassandra Query Language) để tạo một Keyspace tên là `retail_analytics` sử dụng chiến lược sao lưu đơn giản (`SimpleStrategy`) với hệ số sao lưu là 1.
- **Câu lệnh CQL:**
```sql
-- Viết câu lệnh của bạn ở đây
```

**Câu 7:** *(Ap)* Viết câu lệnh CQL để chọn và sử dụng Keyspace `retail_analytics` vừa tạo.
- **Câu lệnh CQL:**
```sql
-- Viết câu lệnh của bạn ở đây
```

**Câu 8:** *(Ap)* Viết câu lệnh CQL để tạo một bảng tên là `store_sales`. Bảng này cần lưu thông tin: `store_id` (văn bản), `sale_date` (ngày giờ), `product_name` (văn bản), `amount` (số thập phân). Thiết lập khóa chính sao cho `store_id` là Partition Key và `sale_date` là Clustering Key sắp xếp giảm dần (mới nhất lên đầu).
- **Câu lệnh CQL:**
```sql
-- Viết câu lệnh của bạn ở đây
```

**Câu 9:** *(Ap)* Viết các câu lệnh CQL để chèn 3 dòng dữ liệu mẫu vào bảng `store_sales` với thông tin tự chọn.
- **Câu lệnh CQL:**
```sql
-- Viết các câu lệnh của bạn ở đây
```

**Câu 10:** *(Ap)* Viết câu lệnh CQL để truy vấn toàn bộ các giao dịch của cửa hàng có mã `STORE_HANOI_01`.
- **Câu lệnh CQL:**
```sql
-- Viết câu lệnh của bạn ở đây
```

**Câu 11:** *(Ap)* Hãy thử thực hiện câu lệnh truy vấn tìm kiếm các giao dịch có số tiền (`amount`) lớn hơn 100 USD mà không chỉ định điều kiện lọc theo `store_id`. Ghi lại thông báo lỗi trả về từ Cassandra và giải thích lý do tại sao Cassandra lại ngăn chặn truy vấn này.
- **Câu lệnh CQL & Thông báo lỗi:**
```sql
-- Viết câu lệnh và dán lỗi ở đây
```
- **Giải thích:** [Viết giải thích ở đây]

**Câu 12:** *(Ap)* Viết câu lệnh CQL để cập nhật số tiền giao dịch của một hóa đơn cụ thể (xác định bởi `store_id` và `sale_date`).
- **Câu lệnh CQL:**
```sql
-- Viết câu lệnh của bạn ở đây
```

**Câu 13:** *(Ap)* Viết câu lệnh CQL để xóa một dòng dữ liệu giao dịch cụ thể khỏi bảng `store_sales`.
- **Câu lệnh CQL:**
```sql
-- Viết câu lệnh của bạn ở đây
```

**Câu 14:** *(Ap)* Viết lệnh để thoát khỏi giao diện dòng lệnh `cqlsh` và dừng container Cassandra bằng lệnh Docker.
- **Lệnh Docker/CQL:**
```bash
# Viết lệnh của bạn ở đây
```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Phân tích luồng ghi dữ liệu (Write Path) của Apache Cassandra. Tại sao Cassandra lại đạt được tốc độ ghi dữ liệu cực nhanh bằng cách ghi tuần tự vào đĩa cứng thông qua CommitLog và Memtable?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 16:** *(An/Ev)* Trong cụm Cassandra gồm 5 máy chủ, nếu cấu hình mức độ nhất quán khi ghi là `Consistency Level = QUORUM`. Hãy tính toán số lượng máy chủ tối thiểu cần phải phản hồi xác nhận ghi thành công để client nhận được thông báo giao dịch hoàn tất.
- **Trả lời:** [Viết câu trả lời và phép tính của bạn ở đây]

**Câu 17:** *(An/Ev)* Phân tích sự đánh đổi (trade-off) trong việc thiết kế bảng dữ liệu theo nguyên tắc Khử chuẩn hóa (Denormalization) trong Cassandra. Việc này gây ra khó khăn gì khi dữ liệu gốc bị thay đổi?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 18:** *(An/Ev)* Tình huống thiết kế khóa: Một trang tin tức trực tuyến sử dụng Cassandra để lưu trữ lượt xem bài viết của độc giả. Nếu họ thiết kế khóa chính là `PRIMARY KEY (article_id, view_time)` với `article_id` là Partition Key. Khi có một bài viết cực kỳ hot (Breaking News) thu hút hàng triệu lượt xem cùng lúc, hiện tượng gì sẽ xảy ra với node chứa bài viết đó? Đề xuất giải pháp khắc phục.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 19:** *(An/Ev)* Một sinh viên kinh tế nhận định: "Vì Cassandra sử dụng kiến trúc Peer-to-Peer, nếu có 2 trong số 3 máy chủ trong cụm bị hỏng cùng lúc, toàn bộ hệ thống dữ liệu sẽ bị mất hoàn toàn và không thể khôi phục." Nhận định này đúng hay sai? Hãy phân tích dựa trên cơ chế phân bổ dữ liệu (Data Replication) của Cassandra.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 20:** *(An/Ev)* Tại sao Apache HBase lại phụ thuộc chặt chẽ vào Apache ZooKeeper và hệ thống file HDFS, trong khi Apache Cassandra lại là một hệ thống độc lập tự vận hành? Sự khác biệt này ảnh hưởng như thế nào đến chi phí bảo trì và độ phức tạp khi vận hành hệ thống của doanh nghiệp?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
[Dán đánh giá vào đây]

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** [Dán câu hỏi của AI]
  - **Trả lời:** [Viết câu trả lời của bạn]

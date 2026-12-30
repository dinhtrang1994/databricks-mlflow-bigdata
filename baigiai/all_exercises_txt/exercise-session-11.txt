# BÀI TẬP BUỔI 11
## Chủ đề: Tổng quan NoSQL & Cơ sở dữ liệu hướng cột (Apache HBase & Cassandra)

> **🎯 Hình thức kiểm tra trên lớp buổi này:** Vẽ sơ đồ luồng đọc/ghi dữ liệu của Cassandra + Vấn đáp nhanh về định lý CAP và thực hành lệnh HBase Shell cơ bản.
> Bài tập này giúp sinh viên làm quen với cách cài đặt và tương tác với cơ sở dữ liệu Wide-Column (Cassandra), thực thi ngôn ngữ CQL, và tư duy thiết kế cấu trúc dữ liệu theo định hướng câu hỏi truy vấn.

### Mục tiêu học thuật
- **[CLO3]**: Giải thích được đặc điểm, phân loại và trường hợp sử dụng của các hệ quản trị NoSQL hướng cột (HBase, Cassandra).
- **[CLO3]**: Thiết kế được cấu trúc khóa chính (Partition Key & Clustering Key) để phân tách tải và sắp xếp dữ liệu tối ưu trong Cassandra.

### Dataset sử dụng trong buổi này
| Tên dataset | Cách tải | Mục đích |
|---|---|---|
| Customer Purchases | Sinh viên chèn các dòng dữ liệu giao dịch trực tiếp thông qua câu lệnh `INSERT` trong CQL | Thực hành ngôn ngữ CQL và kiểm tra cách phân bổ dữ liệu trên đĩa |

### Thiết lập môi trường
```bash
# Thực hiện khởi động Cassandra container
docker compose up -d
# Truy cập vào shell cqlsh của Cassandra
docker exec -it cassandra_db cqlsh
```

### Cấu trúc thư mục làm việc
```
[Project root]/
├── docker-compose.yml    ← File cấu hình Cassandra
└── output/               ← Lưu ảnh chụp màn hình truy vấn
```

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

1. *(R/U)* Giải thích sự khác nhau cốt lõi giữa mô hình giao dịch ACID (của RDBMS) và mô hình tính chất BASE (của NoSQL). Tại sao NoSQL lại chấp nhận tính chất "Nhất quán cuối cùng" (Eventual Consistency)?

2. *(R/U)* Định lý CAP phát biểu gì về 3 yếu tố: Consistency (Tính nhất quán), Availability (Tính sẵn sàng), và Partition Tolerance (Khả năng chịu lỗi phân mảnh)? Tại sao một hệ thống cơ sở dữ liệu lớn phân tán bắt buộc phải thiết kế theo hướng chọn CP hoặc AP mà không thể có cả hai?

3. *(R/U)* Trình bày sự khác biệt về mặt kiến trúc phân tán giữa Apache HBase (kiến trúc Master-Slave) và Apache Cassandra (kiến trúc Peer-to-Peer / phi tập trung). Hệ thống nào sẽ không có điểm lỗi duy nhất (No Single Point of Failure)?

4. *(R/U)* Giải thích khái niệm "Column Family" trong cơ sở dữ liệu hướng cột. Làm thế nào mà một dòng (Row) trong HBase hoặc Cassandra có thể chứa hàng triệu cột mà không làm ảnh hưởng đến hiệu năng lưu trữ và truy vấn như RDBMS?

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

5. *(Ap)* Viết lệnh Docker để khởi chạy một container Cassandra bản 4.1 và đặt tên container là `cassandra_db`, ánh xạ cổng giao tiếp 9042 ra ngoài máy chủ.

6. *(Ap)* Viết câu lệnh CQL (Cassandra Query Language) để tạo một Keyspace tên là `retail_analytics` sử dụng chiến lược sao lưu đơn giản (`SimpleStrategy`) với hệ số sao lưu là 1.

7. *(Ap)* Viết câu lệnh CQL để chọn và sử dụng Keyspace `retail_analytics` vừa tạo.

8. *(Ap)* Viết câu lệnh CQL để tạo một bảng tên là `store_sales`. Bảng này cần lưu thông tin: `store_id` (văn bản), `sale_date` (ngày giờ), `product_name` (văn bản), `amount` (số thập phân). Thiết lập khóa chính sao cho `store_id` là Partition Key và `sale_date` là Clustering Key sắp xếp giảm dần (mới nhất lên đầu).

9. *(Ap)* Viết các câu lệnh CQL để chèn 3 dòng dữ liệu mẫu vào bảng `store_sales` với thông tin tự chọn.

10. *(Ap)* Viết câu lệnh CQL để truy vấn toàn bộ các giao dịch của cửa hàng có mã `STORE_HANOI_01`.

11. *(Ap)* Hãy thử thực hiện câu lệnh truy vấn tìm kiếm các giao dịch có số tiền (`amount`) lớn hơn 100 USD mà không chỉ định điều kiện lọc theo `store_id`. Ghi lại thông báo lỗi trả về từ Cassandra và giải thích lý do tại sao Cassandra lại ngăn chặn truy vấn này.

12. *(Ap)* Viết câu lệnh CQL để cập nhật số tiền giao dịch của một hóa đơn cụ thể (xác định bởi `store_id` và `sale_date`).

13. *(Ap)* Viết câu lệnh CQL để xóa một dòng dữ liệu giao dịch cụ thể khỏi bảng `store_sales`.

14. *(Ap)* Viết lệnh để thoát khỏi giao diện dòng lệnh `cqlsh` và dừng container Cassandra bằng lệnh Docker.

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

15. *(An/Ev)* Phân tích luồng ghi dữ liệu (Write Path) của Apache Cassandra. Tại sao Cassandra lại đạt được tốc độ ghi dữ liệu cực nhanh (gần như tức thời ở mức mili-giây) bằng cách ghi tuần tự vào đĩa cứng thông qua CommitLog và Memtable mà không cần thực hiện tìm kiếm ngẫu nhiên trên đĩa?

16. *(An/Ev)* Trong cụm Cassandra gồm 5 máy chủ, nếu cấu hình mức độ nhất quán khi ghi là `Consistency Level = QUORUM`. Hãy tính toán số lượng máy chủ tối thiểu cần phải phản hồi xác nhận ghi thành công để client nhận được thông báo giao dịch hoàn tất.

17. *(An/Ev)* Phân tích sự đánh đổi (trade-off) trong việc thiết kế bảng dữ liệu theo nguyên tắc Khử chuẩn hóa (Denormalization) trong Cassandra. Việc tạo ra nhiều bảng chứa cùng một nội dung dữ liệu để phục vụ cho các câu hỏi truy vấn khác nhau sẽ gây ra khó khăn gì khi dữ liệu gốc bị thay đổi (ví dụ khách hàng cập nhật số điện thoại mới)?

18. *(An/Ev)* Tình huống thiết kế khóa: Một trang tin tức trực tuyến sử dụng Cassandra để lưu trữ lượt xem bài viết của độc giả. Nếu họ thiết kế khóa chính là `PRIMARY KEY (article_id, view_time)` với `article_id` là Partition Key. Khi có một bài viết cực kỳ hot (Breaking News) thu hút hàng triệu lượt xem cùng lúc, hiện tượng gì sẽ xảy ra với node chứa bài viết đó? Đề xuất giải pháp khắc phục.

19. *(An/Ev)* Một sinh viên kinh tế nhận định: "Vì Cassandra sử dụng kiến trúc Peer-to-Peer, nếu có 2 trong số 3 máy chủ trong cụm bị hỏng cùng lúc, toàn bộ hệ thống dữ liệu sẽ bị mất hoàn toàn và không thể khôi phục." Nhận định này đúng hay sai? Hãy phân tích dựa trên cơ chế phân bổ dữ liệu (Data Replication) của Cassandra.

20. *(An/Ev)* Tại sao Apache HBase lại phụ thuộc chặt chẽ vào Apache ZooKeeper và hệ thống file HDFS, trong khi Apache Cassandra lại là một hệ thống độc lập tự vận hành? Sự khác biệt này ảnh hưởng như thế nào đến chi phí bảo trì và độ phức tạp khi vận hành hệ thống của doanh nghiệp?

---

### Hướng dẫn tự chấm điểm (dùng AI)

Copy toàn bộ phần trả lời và mã code của bạn, gửi cho AI với prompt sau để nhận đánh giá chi tiết:

```
Tôi vừa hoàn thành bài tập buổi 11 môn Big Data với chủ đề "Tổng quan NoSQL & Cơ sở dữ liệu hướng cột (Apache HBase & Cassandra)".
Hình thức kiểm tra trên lớp sẽ là Vẽ sơ đồ luồng đọc/ghi dữ liệu của Cassandra + Vấn đáp nhanh về định lý CAP và thực hành lệnh HBase Shell cơ bản.

[Dán phần trả lời các câu hỏi và code chạy thực tế của bạn vào đây]

Hãy đánh giá bài làm của tôi theo các tiêu chí sau:
1. Giải thích chính xác định lý CAP và mô hình BASE của NoSQL.
2. Cú pháp các câu lệnh CQL (tạo keyspace, tạo bảng với Partition/Clustering key, chèn và truy vấn dữ liệu) có chính xác không.
3. Khả năng lập luận và hiểu biết về luồng đọc/ghi của Cassandra cũng như các thiết kế tránh lỗi Hotspotting.

Cuối cùng, hãy đóng vai một giảng viên dạy Big Data để đặt cho tôi 1 câu hỏi kiểm tra nhanh về sự khác biệt giữa Partition Key và Clustering Key dựa trên bảng dữ liệu tôi đã thiết kế.
```

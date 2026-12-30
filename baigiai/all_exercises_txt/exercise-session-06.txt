# BÀI TẬP BUỔI 06
## Chủ đề: Nhập dữ liệu từ EDW/RDBMS với Apache Sqoop & Apache Flume

> **🎯 Hình thức kiểm tra trên lớp buổi này:** Vấn đáp nhanh phân biệt Batch (Sqoop) vs Stream (Flume) + Demo Docker Lab 1 (MariaDB sang HDFS) và Lab 2 (Thu thập log bằng Flume).
> Bài tập này giúp sinh viên thực hành các câu lệnh nhập/xuất dữ liệu dạng lô bằng Apache Sqoop và cấu hình luồng thu thập dữ liệu log thời gian thực bằng Apache Flume.

### Mục tiêu học thuật
- **[CLO1]**: Sử dụng Sqoop và Flume để thu thập dữ liệu vào hệ thống Big Data.
- **[CLO1]**: Thiết lập và cấu hình được các thành phần Source, Channel, Sink trong Flume Agent để xây dựng luồng dữ liệu tự động.

### Dataset sử dụng trong buổi này
| Tên dataset | Cách tải | Mục đích |
|---|---|---|
| Ecom Customer Orders | Sử dụng bảng dữ liệu mẫu được khởi tạo trong container MariaDB | Thực hành lệnh Sqoop import/export sang HDFS |
| Web Server Logs | Sinh viên tự tạo luồng log giả lập bằng lệnh `echo` hoặc tệp tin log | Thực hành thu thập dữ liệu streaming bằng Flume |

### Thiết lập môi trường
```bash
# Khởi động môi trường MariaDB và Hadoop HDFS
docker compose up -d
```

### Cấu trúc thư mục làm việc
```
[Project root]/
├── docker-compose.yml    ← File cấu hình các container
├── data/                 ← Thư mục chứa tệp tin cấu hình flume.conf
└── output/               ← Lưu kết quả kiểm tra HDFS
```

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

1. *(R/U)* Giải thích sự khác biệt cốt lõi giữa cơ chế di chuyển dữ liệu dạng lô (Batch Migration - Sqoop) và thu thập dữ liệu dạng dòng liên tục (Streaming Collection - Flume). Nêu 1 ví dụ cụ thể cho mỗi loại trong thực tế kinh doanh.

2. *(R/U)* Tại sao nói Apache Sqoop thực chất chỉ là một chương trình sinh mã (code generator) chạy MapReduce chứ bản thân nó không có tiến trình chạy nền (daemon service) luôn hoạt động?

3. *(R/U)* Trình bày vai trò của 3 thành phần chính trong một Flume Agent: Source, Channel, và Sink. Giải thích tại sao một Transaction (giao dịch dữ liệu) trong Flume chỉ được coi là thành công khi dữ liệu đã được ghi hoàn tất vào Sink.

4. *(R/U)* So sánh ưu nhược điểm về mặt hiệu năng và an toàn dữ liệu giữa hai loại bộ đệm trung gian trong Flume: Memory Channel và File Channel.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

5. *(Ap)* Viết câu lệnh Sqoop để nhập (import) toàn bộ dữ liệu từ bảng `customer_orders` trong MariaDB vào thư mục `/user/hadoop/orders` trên HDFS. Sử dụng tài khoản `root` và mật khẩu `bigdata_secret`.

6. *(Ap)* Viết câu lệnh Sqoop để nhập dữ liệu từ MariaDB vào HDFS nhưng giới hạn chỉ sử dụng duy nhất 1 Mapper (luồng xử lý song song) để tránh gây nghẽn cho cơ sở dữ liệu gốc.

7. *(Ap)* Hoàn thiện câu lệnh Sqoop import dưới đây để thực hiện nhập dữ liệu tăng trưởng (Incremental Import) theo chế độ `append`, dựa trên cột khóa chính tự tăng là `order_id`, với giá trị biên của lần chạy trước là 100:

   ```bash
   # TODO: Điền các tham số còn thiếu cho lệnh Sqoop incremental
   docker exec -it hadoop_sandbox sqoop import \
     --connect jdbc:mysql://mariadb_db/ecom_db \
     --username root \
     --password bigdata_secret \
     --table customer_orders \
     --target-dir /user/hadoop/orders_incremental \
     --incremental ___ \
     --check-column ___ \
     --last-value ___
   ```

8. *(Ap)* Viết câu lệnh Sqoop import sử dụng chế độ `lastmodified` dựa trên cột thời gian `created_at` để cập nhật các dòng dữ liệu được chỉnh sửa hoặc thêm mới sau thời điểm `2026-06-28 00:00:00`.

9. *(Ap)* Viết câu lệnh Sqoop export để xuất ngược dữ liệu từ thư mục `/user/hadoop/processed_reports` trên HDFS về bảng `monthly_reports` trong MariaDB.

10. *(Ap)* Để tránh việc lưu dữ liệu dở dang khi lệnh Sqoop export bị lỗi giữa chừng, viết câu lệnh Sqoop export có sử dụng tham số `--staging-table` để nạp dữ liệu vào bảng trung gian trước khi ghi vào bảng chính.

11. *(Ap)* Viết cấu hình cho một Flume Agent (đặt tên là `a1`) có Source đọc dữ liệu từ cổng mạng (Netcat Source trên cổng 44444), lưu trữ tạm thời trong bộ nhớ (Memory Channel), và in kết quả ra terminal (Logger Sink). Hoàn thành phần cấu hình còn thiếu:

    ```properties
    # Name the components on this agent
    a1.sources = r1
    a1.sinks = k1
    a1.channels = c1

    # Describe/configure the source
    a1.sources.r1.type = netcat
    a1.sources.r1.bind = 0.0.0.0
    a1.sources.r1.port = 44444

    # Describe the sink
    # TODO: Thiết lập loại Sink để hiển thị ra log terminal
    a1.sinks.k1.type = ___

    # Use a channel which buffers events in memory
    a1.channels.c1.type = memory
    a1.channels.c1.capacity = 1000
    a1.channels.c1.transactionCapacity = 100

    # Bind the source and sink to the channel
    a1.sources.r1.channels = c1
    a1.sinks.k1.channel = c1
    ```

12. *(Ap)* Viết lệnh Docker để khởi chạy Flume Agent sử dụng file cấu hình `flume-netcat-logger.conf` vừa viết ở câu 11.

13. *(Ap)* Sử dụng công cụ `telnet` hoặc lệnh `nc` gửi một thông điệp "Hello Big Data" tới cổng 44444 của Flume Agent và chụp lại màn hình log của Flume hiển thị thông điệp nhận được.

14. *(Ap)* Viết cấu hình thay đổi Sink của Flume Agent ở câu 11 từ Logger sang HDFS Sink để tự động lưu trữ dữ liệu nhận được vào thư mục `hdfs://namenode:9000/user/flume/events/` trên HDFS.

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

15. *(An/Ev)* Phân tích rủi ro khi chạy lệnh Sqoop import với số lượng mappers (`-m` hoặc `--num-mappers`) quá lớn (ví dụ: `-m 40`) đối với cơ sở dữ liệu giao dịch đang vận hành trực tiếp của doanh nghiệp (Production Database). Hãy đề xuất giải pháp kiểm soát tải.

16. *(An/Ev)* Giả sử một bảng dữ liệu trong RDBMS không có cột khóa chính tự tăng (ID) và cũng không có cột thời gian cập nhật. Chúng ta có thể thực hiện nhập dữ liệu tăng trưởng (Incremental Import) bằng Sqoop cho bảng này được không? Tại sao?

17. *(An/Ev)* Phân tích hiện tượng "mất dữ liệu khi mất điện" của Memory Channel trong Flume. Trong trường hợp doanh nghiệp thu thập dữ liệu log lịch sử giao dịch thanh toán của khách hàng, việc lựa chọn Memory Channel có chấp nhận được không? Tại sao?

18. *(An/Ev)* Giải thích cách thức Flume xử lý lỗi (Fault Tolerance) khi kết nối mạng giữa Flume Agent và hệ thống lưu trữ đích HDFS bị ngắt đột ngột. Bộ đệm Channel giúp bảo vệ dữ liệu như thế nào trong khoảng thời gian mất kết nối này?

19. *(An/Ev)* Lập luận phản biện: Một kỹ sư đề xuất: "Để thu thập file log từ 10 máy chủ Web, chúng ta nên viết một script Python tự động quét file log và chạy lệnh Sqoop import mỗi 5 phút để đưa dữ liệu lên HDFS." Hãy phản biện đề xuất này bằng cách chỉ ra 2 điểm yếu lớn so với việc sử dụng Flume Agent.

20. *(An/Ev)* Đánh giá tính khả thi: Một doanh nghiệp muốn xây dựng hệ thống phân tích dữ liệu mạng xã hội (Facebook, TikTok) thời gian thực để đánh giá phản hồi của khách hàng. Hãy lập luận xem doanh nghiệp nên chọn Sqoop hay Flume làm công cụ thu thập dữ liệu đầu vào và giải thích lý do.

---

### Hướng dẫn tự chấm điểm (dùng AI)

Copy toàn bộ phần trả lời và mã code của bạn, gửi cho AI với prompt sau để nhận đánh giá chi tiết:

```
Tôi vừa hoàn thành bài tập buổi 06 môn Big Data với chủ đề "Nhập dữ liệu từ EDW/RDBMS với Apache Sqoop & Apache Flume".
Hình thức kiểm tra trên lớp sẽ là Vấn đáp nhanh phân biệt Batch (Sqoop) vs Stream (Flume) + Demo Docker Lab 1 và Lab 2.

[Dán phần trả lời các câu hỏi và code cấu hình của bạn vào đây]

Hãy đánh giá bài làm của tôi theo các tiêu chí sau:
1. Hiểu biết chính xác về cơ chế hoạt động song song của Sqoop và luồng xử lý Source -> Channel -> Sink của Flume.
2. Cú pháp các câu lệnh Sqoop import (đặc biệt là chế độ incremental) và cấu hình Flume Agent có đúng kỹ thuật không.
3. Khả năng phân tích trade-off về mặt an toàn dữ liệu và tải hệ thống của các phương án thiết kế.

Cuối cùng, hãy đóng vai Giảng viên hỏi tôi 1 câu hỏi phản biện về việc xử lý thế nào nếu dữ liệu nguồn trong RDBMS có chứa ký tự phân tách trùng với ký tự phân tách của tệp tin đích trên HDFS.
```

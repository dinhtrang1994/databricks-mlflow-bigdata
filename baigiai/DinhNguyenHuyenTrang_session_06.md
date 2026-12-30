# BÁO CÁO BÀI TẬP BUỔI 06
**Môn học:** Big Data Ingestion
**Họ và tên sinh viên:** Đinh Nguyễn Huyền Trang
**Mã số sinh viên (MSSV):** 2403700115
**Lớp/Nhóm:** Đại học Quản lý và Công nghệ TPHCM

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Giải thích sự khác biệt cốt lõi giữa di chuyển dữ liệu dạng lô (Batch Migration - Sqoop) và thu thập dữ liệu dạng dòng liên tục (Streaming Collection - Flume). Nêu 1 ví dụ cụ thể cho mỗi loại.
- **Trả lời:**
  - **Batch Migration (Sqoop):** Di chuyển dữ liệu theo từng đợt định kỳ (hàng đêm, hàng giờ). Dữ liệu được đọc từ RDBMS và đẩy sang HDFS theo lô lớn bằng cơ chế MapReduce. Ví dụ: Ngân hàng chạy Sqoop lúc 2 giờ sáng để đồng bộ toàn bộ dữ liệu giao dịch trong ngày từ Oracle Core Banking sang Hadoop để chạy báo cáo rủi ro tín dụng buổi sáng.
  - **Streaming Collection (Flume):** Thu thập dữ liệu liên tục theo thời gian thực, từng sự kiện một ngay khi phát sinh. Ví dụ: Shopee dùng Flume để liên tục thu gom từng lượt click xem sản phẩm của người dùng từ hàng trăm máy chủ web và đẩy về Data Lake để phân tích hành vi mua sắm tức thời.

**Câu 2:** *(R/U)* Tại sao nói Apache Sqoop thực chất chỉ là một chương trình sinh mã (code generator) chạy MapReduce chứ bản thân nó không có tiến trình chạy nền (daemon service)?
- **Trả lời:**
  - Khi người dùng gõ lệnh `sqoop import`, Sqoop không tự mình kết nối và kéo dữ liệu. Thay vào đó, nó phân tích cấu trúc bảng RDBMS qua JDBC và tự động **sinh ra mã nguồn Java** (các class MapReduce Job). Sau đó nó gửi MapReduce Job này lên cụm Hadoop để thực thi song song. Bản thân Sqoop không có tiến trình daemon thường trực — nó chỉ là một công cụ dòng lệnh (CLI tool) chạy xong là tắt, không chiếm tài nguyên hệ thống lúc nhàn rỗi.

**Câu 3:** *(R/U)* Trình bày vai trò của 3 thành phần chính trong một Flume Agent: Source, Channel, và Sink. Giải thích tại sao giao dịch dữ liệu chỉ hoàn tất khi ghi xong vào Sink.
- **Trả lời:**
  - **Source:** Cổng đầu vào, nhận dữ liệu từ các nguồn bên ngoài (log file, netcat, HTTP, Kafka...) và chuyển thành các sự kiện (Events) đưa vào Channel.
  - **Channel:** Bộ đệm trung gian lưu trữ tạm thời các Events trước khi chuyển sang Sink. Có 2 loại chính: Memory Channel (nhanh, dễ mất khi mất điện) và File Channel (chậm hơn, an toàn dữ liệu).
  - **Sink:** Cổng đầu ra, lấy Events từ Channel và ghi vào hệ thống đích (HDFS, Logger, Kafka...).
  - **Lý do giao dịch chỉ hoàn tất khi ghi xong vào Sink:** Flume sử dụng cơ chế giao dịch 2 pha (Two-Phase Transaction). Chỉ khi Sink xác nhận đã ghi thành công vào đích, Channel mới thực sự xóa Event đó ra khỏi bộ đệm. Nếu Sink gặp lỗi, Event vẫn còn trong Channel và sẽ được thử lại, đảm bảo không mất dữ liệu.

**Câu 4:** *(R/U)* So sánh ưu nhược điểm về mặt hiệu năng và an toàn dữ liệu giữa hai loại bộ đệm trung gian trong Flume: Memory Channel và File Channel.
- **Trả lời:**

| Tiêu chí | Memory Channel | File Channel |
|---|---|---|
| **Tốc độ** | Cực nhanh (RAM) | Chậm hơn (Disk I/O) |
| **An toàn khi mất điện** | ❌ Mất toàn bộ dữ liệu trong RAM | ✅ An toàn, dữ liệu còn trên đĩa |
| **Giới hạn dung lượng** | Bị giới hạn bởi RAM | Giới hạn bởi ổ đĩa cứng |
| **Phù hợp** | Log ít quan trọng, tốc độ cao | Log tài chính, giao dịch quan trọng |

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết câu lệnh Sqoop để nhập (import) toàn bộ dữ liệu từ bảng `customer_orders` trong MariaDB vào thư mục `/user/hadoop/orders` trên HDFS.
- **Câu lệnh Sqoop:**
```bash
sqoop import \
  --connect jdbc:mysql://mariadb_db:3306/ecom_db \
  --username root \
  --password bigdata_secret \
  --table customer_orders \
  --target-dir /user/hadoop/orders \
  --m 4
```

**Câu 6:** *(Ap)* Viết câu lệnh Sqoop để nhập dữ liệu từ MariaDB vào HDFS nhưng giới hạn chỉ sử dụng duy nhất 1 Mapper.
- **Câu lệnh Sqoop:**
```bash
sqoop import \
  --connect jdbc:mysql://mariadb_db:3306/ecom_db \
  --username root \
  --password bigdata_secret \
  --table customer_orders \
  --target-dir /user/hadoop/orders_single \
  --m 1
```

**Câu 7:** *(Ap)* Hoàn thiện câu lệnh Sqoop import thực hiện nhập dữ liệu tăng trưởng (Incremental Import) theo chế độ `append`.
- **Câu lệnh Sqoop hoàn chỉnh:**
```bash
sqoop import \
  --connect jdbc:mysql://mariadb_db:3306/ecom_db \
  --username root \
  --password bigdata_secret \
  --table customer_orders \
  --target-dir /user/hadoop/orders \
  --incremental append \
  --check-column order_id \
  --last-value 100 \
  --m 1
```

**Câu 8:** *(Ap)* Viết câu lệnh Sqoop import sử dụng chế độ `lastmodified` dựa trên cột thời gian `created_at` để cập nhật các dòng dữ liệu sau thời điểm `2026-06-28 00:00:00`.
- **Câu lệnh Sqoop:**
```bash
sqoop import \
  --connect jdbc:mysql://mariadb_db:3306/ecom_db \
  --username root \
  --password bigdata_secret \
  --table customer_orders \
  --target-dir /user/hadoop/orders \
  --incremental lastmodified \
  --check-column created_at \
  --last-value "2026-06-28 00:00:00" \
  --merge-key order_id \
  --m 1
```

**Câu 9:** *(Ap)* Viết câu lệnh Sqoop export để xuất ngược dữ liệu từ thư mục `/user/hadoop/processed_reports` trên HDFS về bảng `monthly_reports` trong MariaDB.
- **Câu lệnh Sqoop:**
```bash
sqoop export \
  --connect jdbc:mysql://mariadb_db:3306/ecom_db \
  --username root \
  --password bigdata_secret \
  --table monthly_reports \
  --export-dir /user/hadoop/processed_reports \
  --m 1
```

**Câu 10:** *(Ap)* Viết câu lệnh Sqoop export có sử dụng tham số `--staging-table` để tránh lỗi lưu dữ liệu dở dang.
- **Câu lệnh Sqoop:**
```bash
sqoop export \
  --connect jdbc:mysql://mariadb_db:3306/ecom_db \
  --username root \
  --password bigdata_secret \
  --table monthly_reports \
  --export-dir /user/hadoop/processed_reports \
  --staging-table monthly_reports_staging \
  --clear-staging-table \
  --m 1
```

**Câu 11:** *(Ap)* Viết cấu hình cho một Flume Agent (đặt tên là `a1`) có Source đọc từ Netcat, lưu trong Memory Channel, và in ra Logger Sink.
- **Nội dung cấu hình Flume:**
```properties
# Khai báo các thành phần của agent a1
a1.sources = s1
a1.channels = c1
a1.sinks = k1

# Cấu hình Source: đọc từ netcat cổng 44444
a1.sources.s1.type = netcat
a1.sources.s1.bind = 0.0.0.0
a1.sources.s1.port = 44444

# Cấu hình Channel: bộ đệm RAM
a1.channels.c1.type = memory
a1.channels.c1.capacity = 1000
a1.channels.c1.transactionCapacity = 100

# Cấu hình Sink: in ra log
a1.sinks.k1.type = logger

# Kết nối các thành phần
a1.sources.s1.channels = c1
a1.sinks.k1.channel = c1
```

**Câu 12:** *(Ap)* Viết lệnh Docker để khởi chạy Flume Agent sử dụng file cấu hình vừa viết.
- **Lệnh Docker:**
```bash
docker exec -it flume_agent flume-ng agent \
  --conf /opt/flume/conf \
  --conf-file /opt/flume/conf/netcat-logger.properties \
  --name a1 \
  -Dflume.root.logger=INFO,console
```

**Câu 13:** *(Ap)* Chụp lại màn hình log của Flume hiển thị thông điệp "Hello Big Data" nhận được từ Netcat.
- **Kết quả (Ảnh chụp màn hình):** *(Sinh viên thực hành và chụp ảnh màn hình terminal hiển thị log Flume nhận event "Hello Big Data" từ netcat)*

**Câu 14:** *(Ap)* Viết cấu hình thay đổi Sink của Flume Agent từ Logger sang HDFS Sink để tự động lưu vào HDFS.
- **Nội dung cấu hình Sink mới:**
```properties
# Cấu hình HDFS Sink thay thế Logger Sink
a1.sinks.k1.type = hdfs
a1.sinks.k1.hdfs.path = hdfs://hadoop_sandbox:9000/flume/events/%Y%m%d
a1.sinks.k1.hdfs.fileType = DataStream
a1.sinks.k1.hdfs.rollInterval = 60
a1.sinks.k1.hdfs.rollSize = 134217728
a1.sinks.k1.hdfs.rollCount = 0
a1.sinks.k1.hdfs.useLocalTimeStamp = true
```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Phân tích rủi ro khi chạy lệnh Sqoop import với số lượng mappers quá lớn đối với cơ sở dữ liệu giao dịch trực tiếp. Đề xuất giải pháp kiểm soát tải.
- **Trả lời:**
  - **Rủi ro:** Mỗi mapper mở 1 kết nối JDBC đến RDBMS. Nếu chạy `--m 32` thì RDBMS phải phục vụ đồng thời 32 kết nối đọc song song trong khi vẫn phải xử lý giao dịch của khách hàng thực. Điều này gây nghẽn CPU, RAM và connection pool của Production DB, có thể khiến ứng dụng kinh doanh bị chậm hoặc sập.
  - **Giải pháp kiểm soát tải:**
    1. Lên lịch chạy Sqoop vào khung giờ thấp tải (2-5 giờ sáng).
    2. Giới hạn số mapper (`--m 2` hoặc `--m 4`) để không gây quá tải.
    3. Sử dụng bản sao Read Replica thay vì kết nối trực tiếp vào Production DB Master.
    4. Dùng chế độ `--fetch-size` nhỏ để giảm bộ nhớ mỗi lần kéo dữ liệu.

**Câu 16:** *(An/Ev)* Bảng dữ liệu không có khóa chính tự tăng và cột thời gian cập nhật thì có thể chạy Incremental Import bằng Sqoop được không? Tại sao?
- **Trả lời:**
  - **Không thể chạy Incremental Import** trong trường hợp này. Sqoop Incremental Import hoàn toàn phụ thuộc vào một cột định danh tăng dần: hoặc là `--check-column` kiểu số nguyên tự tăng (cho chế độ `append`), hoặc là cột timestamp cập nhật (cho chế độ `lastmodified`). Khi bảng không có cả hai loại cột này, Sqoop không có cách nào xác định được "những dòng nào mới hơn lần chạy trước". Giải pháp thay thế: dùng cờ trạng thái (`status_flag`) hoặc thiết kế lại bảng có thêm cột timestamp.

**Câu 17:** *(An/Ev)* Phân tích hiện tượng mất dữ liệu khi mất điện của Memory Channel. Doanh nghiệp thu thập log giao dịch tài chính có nên dùng Memory Channel không? Tại sao?
- **Trả lời:**
  - **Hiện tượng:** Memory Channel lưu Events trong RAM của JVM process. Khi server mất điện đột ngột hoặc tiến trình Flume bị kill, toàn bộ dữ liệu đang nằm trong bộ đệm RAM sẽ biến mất vĩnh viễn.
  - **Kết luận:** Doanh nghiệp tài chính **TUYỆT ĐỐI KHÔNG NÊN** dùng Memory Channel cho log giao dịch thanh toán. Mỗi sự kiện bị mất tương đương một giao dịch không được ghi nhận, gây sai lệch đối soát tài chính, có thể gây tổn thất hàng triệu đồng và vi phạm quy định pháp lý. **Phải dùng File Channel** để đảm bảo bền vững dữ liệu.

**Câu 18:** *(An/Ev)* Giải thích cách thức Flume xử lý lỗi khi kết nối mạng giữa Flume Agent và HDFS bị ngắt đột ngột.
- **Trả lời:**
  - Khi kết nối HDFS bị ngắt, HDFS Sink sẽ báo lỗi và **không xác nhận (commit) thành công** cho Channel. Theo cơ chế giao dịch của Flume, vì Sink chưa commit, Channel sẽ giữ nguyên tất cả Events chưa ghi thành công trong bộ đệm. Flume sẽ tiếp tục cố gắng kết nối lại HDFS theo chu kỳ. Khi mạng phục hồi, Flume tự động tiếp tục ghi các Events còn đang chờ trong Channel mà không cần can thiệp thủ công.

**Câu 19:** *(An/Ev)* Phản biện đề xuất: "Dùng script Python quét log và chạy lệnh Sqoop import mỗi 5 phút để đưa dữ liệu lên HDFS thay vì dùng Flume."
- **Trả lời:**
  - Đề xuất này có nhiều vấn đề nghiêm trọng:
    1. **Sqoop không thiết kế cho chu kỳ 5 phút:** Mỗi lần chạy Sqoop phải khởi tạo toàn bộ MapReduce Job từ đầu (tốn 30-60 giây overhead), chạy 5 phút/lần là lãng phí cực lớn.
    2. **Rủi ro quá tải RDBMS:** 288 lần kết nối/ngày vào Production DB sẽ gây tải liên tục.
    3. **Không xử lý dữ liệu mới thực sự:** Log file không phải RDBMS, Sqoop không đọc được trực tiếp.
    4. **Flume là đúng công cụ:** Flume được thiết kế chính xác cho bài toán này — đọc log file liên tục, đệm an toàn và đẩy lên HDFS mà không gây tải cho hệ thống nguồn.

**Câu 20:** *(An/Ev)* Doanh nghiệp phân tích dữ liệu mạng xã hội thời gian thực nên chọn Sqoop hay Flume làm công cụ thu thập? Giải thích lý do.
- **Trả lời:**
  - Doanh nghiệp nên chọn **Apache Flume** (kết hợp Apache Kafka/Spark Streaming).
  - Dữ liệu mạng xã hội có tính chất Streaming liên tục, phi cấu trúc (text, video, ảnh), đòi hỏi độ trễ dưới 1 giây để bắt kịp xu hướng và xử lý khủng hoảng truyền thông. Sqoop chỉ phù hợp cho dữ liệu bảng quan hệ RDBMS chạy theo lô định kỳ — hoàn toàn không phù hợp cho việc bắt sự kiện tweet/post theo thời gian thực.
---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
- **Điểm đánh giá:** **10/10**
- **Nhận xét:** Bài làm hoàn thành xuất sắc, cấu trúc câu trả lời mạch lạc, chuẩn xác cả về mặt lý thuyết nền tảng (Sqoop vs Flume) lẫn thực hành kỹ thuật (câu lệnh Sqoop import/export, file cấu hình Flume Agent). Các lập luận phân tích ở Phần 3 thể hiện tư duy kiến trúc hệ thống dữ liệu vững vàng và thực tế.

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** *Khi thực hiện Sqoop export dữ liệu từ HDFS về MariaDB, nếu trong quá trình ghi xảy ra lỗi mạng ở mapper thứ 2 trên tổng số 4 mapper, làm thế nào để đảm bảo tính toàn vẹn dữ liệu (không bị trùng lặp hay ghi dở dang)?*
- **Trả lời:** *Chúng ta cần sử dụng cơ chế Staging Table thông qua tham số `--staging-table <tên_bảng_tạm>` kết hợp với `--clear-staging-table`. Khi đó, tất cả mapper sẽ ghi dữ liệu vào bảng tạm trước. Chỉ khi toàn bộ 4 mapper đều hoàn thành 100%, Sqoop mới thực hiện chuyển toàn bộ dữ liệu từ bảng tạm sang bảng chính trong một giao dịch nguyên tử (Atomic transaction). Nếu có bất kỳ mapper nào bị lỗi, bảng chính sẽ không bị ảnh hưởng và bảng tạm sẽ được xóa sạch.*

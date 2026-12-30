# BÁO CÁO BÀI TẬP BUỔI 09
**Môn học:** Big Data Ingestion
**Họ và tên sinh viên:** [Điền họ và tên]
**Mã số sinh viên (MSSV):** [Điền MSSV]
**Lớp/Nhóm:** [Điền Lớp/Nhóm]

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Apache Kafka là gì? Giải thích vai trò của mô hình xuất bản - đăng ký thông điệp (Publish/Subscribe Messaging) trong kiến trúc dữ liệu lớn thời gian thực.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 2:** *(R/U)* Phân biệt các khái niệm cốt lõi trong Kafka: Producer, Consumer, Topic, Partition, Broker, và ZooKeeper.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 3:** *(R/U)* Giải thích vai trò của "Offset" trong Kafka Partition. Làm thế nào mà Consumer có thể biết được mình đã đọc đến tin nhắn nào và tự động khôi phục vị trí đọc sau khi bị sập?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 4:** *(R/U)* Khái niệm "Flafka" là gì? Trình bày cách thức kết hợp thế mạnh của Apache Flume và Apache Kafka trong một đường ống dẫn dữ liệu.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết tệp cấu hình `docker-compose.yml` để khởi chạy cụm đơn gồm 1 Zookeeper và 1 Kafka Broker.
- **Mã cấu hình YAML:**
```yaml
# Hoàn thiện cấu hình của bạn ở đây
```

**Câu 6:** *(Ap)* Viết lệnh Docker để tạo một Topic mới tên là `user-clicks` với số lượng Partitions = 3 và hệ số sao lưu Replication Factor = 1.
- **Lệnh Docker:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 7:** *(Ap)* Viết lệnh Docker để liệt kê tất cả các Topics hiện có trên Kafka Broker vừa khởi chạy.
- **Lệnh Docker:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 8:** *(Ap)* Viết lệnh Docker để xem thông tin chi tiết (Describe) của topic `user-clicks`.
- **Lệnh Docker:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 9:** *(Ap)* Viết lệnh Docker để khởi chạy một Kafka Console Producer tương tác bằng dòng lệnh.
- **Lệnh Docker:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 10:** *(Ap)* Gõ và gửi 3 tin nhắn giả lập hành vi click chuột vào terminal Producer.
- **Các tin nhắn đã gửi:**
```json
// Ghi nhận các tin nhắn ở đây
```

**Câu 11:** *(Ap)* Viết lệnh Docker để khởi chạy một Kafka Console Consumer để đọc toàn bộ các tin nhắn từ lúc bắt đầu. Chụp lại kết quả nhận được.
- **Lệnh Docker:**
```bash
# Viết lệnh của bạn ở đây
```
- **Kết quả (Ảnh chụp màn hình):** [Chèn ảnh chụp màn hình tại đây]

**Câu 12:** *(Ap)* Viết lệnh khởi chạy một Consumer khác thuộc Consumer Group tên là `analytics-group`.
- **Lệnh Docker:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 13:** *(Ap)* Thiết kế sơ đồ phân bổ: Nếu một Topic có 3 Partitions và được đọc bởi một Consumer Group chứa 3 Consumers, thì mỗi Consumer sẽ chịu trách nhiệm đọc dữ liệu từ những Partitions nào?
- **Sơ đồ phân bổ:** [Vẽ sơ đồ bằng văn bản hoặc dán hình ảnh tại đây]

**Câu 14:** *(Ap)* Viết một cấu hình Flume Agent sử dụng Kafka Sink để tự động chuyển tiếp toàn bộ dữ liệu log từ Netcat sang Topic `user-clicks` của Kafka.
- **Nội dung cấu hình Flume:**
```properties
# Hoàn thiện cấu hình của bạn ở đây
```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Phân tích sự đánh đổi (trade-off) giữa việc tăng số lượng Partitions cho một Topic trong Kafka.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 16:** *(An/Ev)* Tại sao thứ tự của các tin nhắn chỉ được đảm bảo trong phạm vi của từng Partition riêng lẻ? Đề xuất cách sử dụng Message Key để giải quyết.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 17:** *(An/Ev)* Giải thích cơ chế hoạt động của Consumer Group. Điều gì xảy ra khi số lượng Consumers lớn hơn số lượng Partitions? Node Consumer thừa ra sẽ hoạt động như thế nào?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 18:** *(An/Ev)* Nếu 1 Broker chứa Leader Partition bị sập nguồn đột ngột, Kafka sẽ xử lý thế nào để đảm bảo hệ thống không bị gián đoạn và dữ liệu không bị mất mát? Giải thích ISR.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 19:** *(An/Ev)* Phản biện đề xuất: "Sử dụng Apache Kafka làm cơ sở dữ liệu chính thay thế cho các hệ thống như MySQL hay HDFS."
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 20:** *(An/Ev)* Thiết kế cấu trúc Topic, số lượng Partitions và cách tổ chức các Consumer Groups cho một công ty Fintech xử lý 50,000 giao dịch/giây với độ trễ dưới 100ms.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
[Dán đánh giá vào đây]

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** [Dán câu hỏi của AI]
  - **Trả lời:** [Viết câu trả lời của bạn]

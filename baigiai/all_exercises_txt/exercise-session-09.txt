# BÀI TẬP BUỔI 09
## Chủ đề: Nhập dữ liệu streaming thời gian thực với Apache Kafka & Flafka

> **🎯 Hình thức kiểm tra trên lớp buổi này:** Vẽ sơ đồ phân bổ Consumer Group và partition trong Broker + Demo gửi tin nhắn stream từ Flume sang Kafka (Flafka).
> Bài tập này hướng dẫn sinh viên cách cài đặt và làm việc với hệ thống phân tán thông điệp (Apache Kafka), thực hành gửi nhận thông điệp (Publish/Subscribe) và xây dựng luồng dữ liệu tích hợp Flume - Kafka.

### Mục tiêu học thuật
- **[CLO3]**: Xây dựng được producer/consumer và quản lý topic trên Apache Kafka.
- **[CLO3]**: Thiết lập được kiến trúc tích hợp Flafka để thu thập và xử lý luồng dữ liệu thời gian thực.

### Dataset sử dụng trong buổi này
| Tên dataset | Cách tải | Mục đích |
|---|---|---|
| Clickstream Events | Sinh viên tự tạo luồng tin nhắn văn bản giả lập hành vi click chuột để gửi vào Kafka Topic | Thực hành gửi nhận dữ liệu thời gian thực giữa các ứng dụng |

### Thiết lập môi trường
```bash
# Khởi động dịch vụ Apache Zookeeper và Kafka Broker bằng Docker
docker compose up -d
```

### Cấu trúc thư mục làm việc
```
[Project root]/
├── docker-compose.yml    ← File cấu hình Zookeeper và Kafka
└── output/               ← Lưu ảnh chụp màn hình kết quả chạy lệnh
```

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

1. *(R/U)* Apache Kafka là gì? Giải thích vai trò của mô hình xuất bản - đăng ký thông điệp (Publish/Subscribe Messaging) trong kiến trúc dữ liệu lớn thời gian thực.

2. *(R/U)* Phân biệt các khái niệm cốt lõi trong Kafka: Producer, Consumer, Topic, Partition, Broker, và ZooKeeper.

3. *(R/U)* Giải thích vai trò của "Offset" trong Kafka Partition. Làm thế nào mà Consumer có thể biết được mình đã đọc đến tin nhắn nào và tự động khôi phục vị trí đọc sau khi bị sập?

4. *(R/U)* Khái niệm "Flafka" là gì? Trình bày cách thức kết hợp thế mạnh của Apache Flume (thu thập log từ máy chủ) và Apache Kafka (phân phối tin nhắn quy mô lớn) trong một đường ống dẫn dữ liệu.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

5. *(Ap)* Viết tệp cấu hình `docker-compose.yml` để khởi chạy cụm đơn gồm 1 Zookeeper và 1 Kafka Broker. Điền vào phần còn thiếu của cấu hình cổng kết nối:

   ```yaml
   version: '3'
   services:
     zookeeper:
       image: confluentinc/cp-zookeeper:7.3.0
       container_name: zookeeper_server
       environment:
         ZOOKEEPER_CLIENT_PORT: 2181

     kafka:
       image: confluentinc/cp-kafka:7.3.0
       container_name: kafka_broker
       ports:
         - "9092:9092"
       environment:
         KAFKA_BROKER_ID: 1
         KAFKA_ZOOKEEPER_CONNECT: zookeeper_server:2181
         # TODO: Thiết lập cổng kết nối cho Client bên ngoài và nội bộ
         KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://___:9092,PLAINTEXT_INTERNAL://kafka:29092
         KAFKA_LISTENER_SECURITY_PROTOCOL_MAP: PLAINTEXT:PLAINTEXT,PLAINTEXT_INTERNAL:PLAINTEXT
         KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
   ```

6. *(Ap)* Viết lệnh Docker để tạo một Topic mới tên là `user-clicks` với số lượng **Partitions = 3** và hệ số sao lưu (**Replication Factor = 1**).

7. *(Ap)* Viết lệnh Docker để liệt kê tất cả các Topics hiện có trên Kafka Broker vừa khởi chạy để kiểm tra xem topic `user-clicks` đã được tạo thành công chưa.

8. *(Ap)* Viết lệnh Docker để xem thông tin chi tiết (Describe) của topic `user-clicks`, hiển thị rõ phân bổ các Partitions trên Broker.

9. *(Ap)* Viết lệnh Docker để khởi chạy một **Kafka Console Producer** tương tác bằng dòng lệnh, sẵn sàng nhập tin nhắn từ bàn phím để gửi vào topic `user-clicks`.

10. *(Ap)* Gõ và gửi 3 tin nhắn giả lập hành vi click chuột vào terminal Producer:
    - `{"user": "A", "action": "click_home"}`
    - `{"user": "B", "action": "click_search"}`
    - `{"user": "A", "action": "add_to_cart"}`

11. *(Ap)* Viết lệnh Docker để khởi chạy một **Kafka Console Consumer** để đọc toàn bộ các tin nhắn từ lúc bắt đầu (`--from-beginning`) có trong topic `user-clicks`. Chụp lại kết quả nhận được hiển thị trên terminal.

12. *(Ap)* Viết lệnh khởi chạy một Consumer khác thuộc **Consumer Group** tên là `analytics-group` để cùng đọc dữ liệu từ topic `user-clicks`.

13. *(Ap)* Thiết kế sơ đồ phân bổ (vẽ bằng chữ hoặc ký hiệu): Nếu một Topic có 3 Partitions và được đọc bởi một Consumer Group chứa 3 Consumers, thì mỗi Consumer sẽ chịu trách nhiệm đọc dữ liệu từ những Partitions nào?

14. *(Ap)* Viết một cấu hình Flume Agent sử dụng **Kafka Sink** để tự động chuyển tiếp toàn bộ dữ liệu log thu thập được từ nguồn Netcat sang Topic `user-clicks` của Kafka. Điền vào phần còn thiếu:

    ```properties
    # Cấu hình Sink của Flume
    a1.sinks.k1.type = org.apache.flume.sink.kafka.KafkaSink
    # TODO: Điền địa chỉ của Kafka Broker và tên Topic
    a1.sinks.k1.kafka.bootstrap.servers = ___
    a1.sinks.k1.kafka.topic = ___
    a1.sinks.k1.kafka.flumeBatchSize = 20
    ```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

15. *(An/Ev)* Phân tích sự đánh đổi (trade-off) giữa việc tăng số lượng Partitions cho một Topic trong Kafka. Việc tăng partitions giúp tăng hiệu năng xử lý song song như thế nào, và đổi lại nó gây ra gánh nặng gì cho việc quản lý của ZooKeeper/Broker?

16. *(An/Ev)* Trong Kafka, thứ tự của các tin nhắn (Message Ordering) chỉ được đảm bảo tuyệt đối trong phạm vi của từng Partition riêng lẻ chứ không được đảm bảo trên toàn bộ Topic. Hãy giải thích tại sao và đề xuất cách sử dụng **Message Key** khi gửi tin nhắn để đảm bảo toàn bộ giao dịch của cùng một khách hàng luôn được xử lý theo đúng thứ tự thời gian.

17. *(An/Ev)* Giải thích cơ chế hoạt động của Consumer Group. Điều gì xảy ra khi số lượng Consumers trong cùng một Consumer Group lớn hơn số lượng Partitions của Topic mà group đó đang đăng ký? Node Consumer thừa ra sẽ hoạt động như thế nào?

18. *(An/Ev)* Tình huống chịu lỗi: Một cụm Kafka gồm 3 Brokers lưu trữ một topic có `Replication Factor = 3`. Nếu 1 Broker chứa Leader Partition bị sập nguồn đột ngột, Kafka sẽ xử lý tình huống này thế nào để đảm bảo hệ thống không bị gián đoạn và dữ liệu không bị mất mát? Giải thích khái niệm ISR (In-Sync Replicas).

19. *(An/Ev)* Lập luận phản biện: Một doanh nghiệp muốn xây dựng hệ thống lưu trữ dữ liệu vĩnh viễn và muốn sử dụng Apache Kafka làm cơ sở dữ liệu chính thay thế cho các hệ thống như MySQL hay Hadoop HDFS. Hãy đóng vai kiến trúc sư dữ liệu phản biện đề xuất này bằng cách chỉ ra các hạn chế về mặt chi phí và khả năng truy vấn ngẫu nhiên của Kafka.

20. *(An/Ev)* Đánh giá tính khả thi: Một công ty Fintech tại Việt Nam muốn xử lý luồng giao dịch thanh toán thời gian thực nhằm phát hiện gian lận. Lượng giao dịch lúc cao điểm đạt 50,000 giao dịch/giây. Hãy thiết kế cấu trúc Topic, số lượng Partitions và cách tổ chức các Consumer Groups phù hợp để đảm bảo hệ thống có độ trễ cực thấp (dưới 100ms).

---

### Hướng dẫn tự chấm điểm (dùng AI)

Copy toàn bộ phần trả lời và ảnh chụp màn hình chạy lệnh của bạn, gửi cho AI với prompt sau để nhận đánh giá chi tiết:

```
Tôi vừa hoàn thành bài tập buổi 09 môn Big Data với chủ đề "Nhập dữ liệu streaming thời gian thực với Apache Kafka & Flafka".
Hình thức kiểm tra trên lớp sẽ là Vẽ sơ đồ phân bổ Consumer Group và partition trong Broker + Demo gửi tin nhắn stream từ Flume sang Kafka (Flafka).

[Dán phần trả lời các câu hỏi và kết quả chạy lệnh của bạn vào đây]

Hãy đánh giá bài làm của tôi theo các tiêu chí sau:
1. Độ chính xác khi mô tả các khái niệm kiến trúc của Kafka (Topic, Partition, Offset, Consumer Group).
2. Lệnh CLI tương tác với Kafka (tạo topic, gửi nhận tin nhắn) có đúng cú pháp thực tế không.
3. Sự logic và chiều sâu trong các phân tích về thứ tự tin nhắn (Message Ordering) và cơ chế chịu lỗi của Kafka.

Cuối cùng, hãy đóng vai một chuyên gia hệ thống phân tán để hỏi tôi 1 câu hỏi phản biện về sự khác biệt giữa cơ chế "At-least-once" và "Exactly-once" delivery trong Kafka và cách cấu hình để đảm bảo an toàn giao dịch tài chính.
```

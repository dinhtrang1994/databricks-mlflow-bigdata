# BÁO CÁO BÀI TẬP BUỔI 09
**Môn học:** Big Data Ingestion
**Họ và tên sinh viên:** Đinh Nguyễn Huyền Trang
**Mã số sinh viên (MSSV):** 2403700115
**Lớp/Nhóm:** Đại học Quản lý và Công nghệ TPHCM

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Apache Kafka là gì? Giải thích vai trò của mô hình xuất bản - đăng ký thông điệp (Publish/Subscribe Messaging) trong kiến trúc dữ liệu lớn thời gian thực.
- **Trả lời:**
  - **Apache Kafka:** Là nền tảng phân tán xử lý luồng sự kiện (Distributed Event Streaming Platform) có độ trễ cực thấp (mili-giây), thông lượng cực cao và khả năng chịu lỗi xuất sắc.
  - **Mô hình Publish/Subscribe:**
    + Bên gửi (**Producer**) chỉ cần đẩy thông điệp vào một kênh phân loại (**Topic**) mà không cần biết ứng dụng nào sẽ đọc.
    + Bên nhận (**Consumer**) đăng ký theo dõi Topic đó và tự động nhận tin nhắn khi có dữ liệu mới.
    + Tách rời hoàn toàn (Decouple) hệ thống nguồn và hệ thống đích, cho phép nhiều hệ thống phân tích khác nhau cùng tiêu thụ một luồng dữ liệu độc lập.

**Câu 2:** *(R/U)* Phân biệt các khái niệm cốt lõi trong Kafka: Producer, Consumer, Topic, Partition, Broker, và ZooKeeper.
- **Trả lời:**
  - **Producer:** Ứng dụng phát sinh và gửi tin nhắn vào Kafka Topic.
  - **Consumer:** Ứng dụng đọc và xử lý tin nhắn từ Kafka Topic.
  - **Topic:** Kênh phân loại logic chứa các thông điệp cùng loại (như kênh "đơn hàng mới", "click chuột người dùng").
  - **Partition:** Phân vùng vật lý của Topic, cho phép dữ liệu được chia nhỏ và phân bổ trên nhiều máy chủ để xử lý song song.
  - **Broker:** Một máy chủ (Node) chạy tiến trình dịch vụ Kafka, trực tiếp lưu trữ các Partition và phục vụ đọc/ghi tin nhắn.
  - **ZooKeeper:** Hệ thống điều phối tập trung, chịu trách nhiệm quản lý cấu hình cụm Broker, bầu chọn Leader và theo dõi trạng thái sống/chết của các node.

**Câu 3:** *(R/U)* Giải thích vai trò của "Offset" trong Kafka Partition. Làm thế nào mà Consumer có thể biết được mình đã đọc đến tin nhắn nào và tự động khôi phục vị trí đọc sau khi bị sập?
- **Trả lời:**
  - **Offset:** Là số nguyên tăng dần duy nhất được gán cho mỗi thông điệp trong một Partition, xác định chính xác vị trí tuần tự của tin nhắn trong file log.
  - **Cơ chế khôi phục:** Consumer định kỳ lưu lại (commit) giá trị offset của tin nhắn đã đọc gần nhất vào topic nội bộ `__consumer_offsets`. Khi Consumer bị sập và khởi động lại, nó tra cứu lại offset đã lưu và tiếp tục đọc từ vị trí tiếp theo — không bị sót hay đọc lặp lại.

**Câu 4:** *(R/U)* Khái niệm "Flafka" là gì? Trình bày cách thức kết hợp thế mạnh của Apache Flume và Apache Kafka trong một đường ống dẫn dữ liệu.
- **Trả lời:**
  - **Flafka:** Là thuật ngữ chỉ kiến trúc tích hợp giữa **Apache Flume** và **Apache Kafka**.
  - **Cách thức kết hợp:**
    + Flume mạnh ở tầng biên: Dễ cài đặt trên hàng trăm máy chủ Web/App để thu thập file log qua các Source chuyên dụng.
    + Flume sử dụng **Kafka Sink** để chuyển tiếp toàn bộ dữ liệu log vào **Kafka Topic**.
    + Kafka đóng vai trò trung tâm phân phối siêu bền vững, chịu tải hàng triệu thông điệp/giây và phân luồng dữ liệu cho các hệ thống phân tích thời gian thực (Spark Streaming, Flink) và lưu trữ lâu dài (HDFS).

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết tệp cấu hình `docker-compose.yml` để khởi chạy cụm đơn gồm 1 Zookeeper và 1 Kafka Broker.
- **Mã cấu hình YAML:**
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
      KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://localhost:9092,PLAINTEXT_INTERNAL://kafka_broker:29092
      KAFKA_LISTENER_SECURITY_PROTOCOL_MAP: PLAINTEXT:PLAINTEXT,PLAINTEXT_INTERNAL:PLAINTEXT
      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
```

**Câu 6:** *(Ap)* Viết lệnh Docker để tạo một Topic mới tên là `user-clicks` với số lượng Partitions = 3 và hệ số sao lưu Replication Factor = 1.
- **Lệnh Docker:**
```bash
docker exec -it kafka_broker kafka-topics --create \
  --bootstrap-server localhost:9092 \
  --replication-factor 1 \
  --partitions 3 \
  --topic user-clicks
```

**Câu 7:** *(Ap)* Viết lệnh Docker để liệt kê tất cả các Topics hiện có trên Kafka Broker vừa khởi chạy.
- **Lệnh Docker:**
```bash
docker exec -it kafka_broker kafka-topics --list \
  --bootstrap-server localhost:9092
```

**Câu 8:** *(Ap)* Viết lệnh Docker để xem thông tin chi tiết (Describe) của topic `user-clicks`.
- **Lệnh Docker:**
```bash
docker exec -it kafka_broker kafka-topics --describe \
  --bootstrap-server localhost:9092 \
  --topic user-clicks
```

**Câu 9:** *(Ap)* Viết lệnh Docker để khởi chạy một Kafka Console Producer tương tác bằng dòng lệnh.
- **Lệnh Docker:**
```bash
docker exec -it kafka_broker kafka-console-producer \
  --bootstrap-server localhost:9092 \
  --topic user-clicks
```

**Câu 10:** *(Ap)* Gõ và gửi 3 tin nhắn giả lập hành vi click chuột vào terminal Producer.
- **Các tin nhắn đã gửi:**
```json
{"user": "A", "action": "click_home", "timestamp": "2026-08-27T10:00:00"}
{"user": "B", "action": "click_search", "timestamp": "2026-08-27T10:00:05"}
{"user": "A", "action": "add_to_cart", "timestamp": "2026-08-27T10:00:12"}
```

**Câu 11:** *(Ap)* Viết lệnh Docker để khởi chạy một Kafka Console Consumer để đọc toàn bộ các tin nhắn từ lúc bắt đầu. Chụp lại kết quả nhận được.
- **Lệnh Docker:**
```bash
docker exec -it kafka_broker kafka-console-consumer \
  --bootstrap-server localhost:9092 \
  --topic user-clicks \
  --from-beginning
```
- **Kết quả (Ảnh chụp màn hình):** *(Sinh viên chụp ảnh màn hình terminal hiển thị 3 tin nhắn JSON được in ra khi Consumer đọc từ đầu topic)*

**Câu 12:** *(Ap)* Viết lệnh khởi chạy một Consumer khác thuộc Consumer Group tên là `analytics-group`.
- **Lệnh Docker:**
```bash
docker exec -it kafka_broker kafka-console-consumer \
  --bootstrap-server localhost:9092 \
  --topic user-clicks \
  --group analytics-group
```

**Câu 13:** *(Ap)* Thiết kế sơ đồ phân bổ: Nếu một Topic có 3 Partitions và được đọc bởi một Consumer Group chứa 3 Consumers, thì mỗi Consumer sẽ chịu trách nhiệm đọc dữ liệu từ những Partitions nào?
- **Sơ đồ phân bổ:**
```
     Topic: user-clicks (3 Partitions)
  ┌──────────────┬──────────────┬──────────────┐
  │ Partition 0  │ Partition 1  │ Partition 2  │
  └──────┬───────┴──────┬───────┴──────┬───────┘
         │              │              │
         ▼              ▼              ▼
  ┌──────────────┐┌──────────────┐┌──────────────┐
  │  Consumer 1  ││  Consumer 2  ││  Consumer 3  │
  └──────────────┘└──────────────┘└──────────────┘
         Consumer Group: analytics-group
(Mỗi Consumer đọc độc quyền 1 Partition — tối ưu song song hóa 100%)
```

**Câu 14:** *(Ap)* Viết một cấu hình Flume Agent sử dụng Kafka Sink để tự động chuyển tiếp toàn bộ dữ liệu log từ Netcat sang Topic `user-clicks` của Kafka.
- **Nội dung cấu hình Flume:**
```properties
# Khai báo các thành phần
a1.sources = s1
a1.channels = c1
a1.sinks = k1

# Nguồn: Netcat cổng 44444
a1.sources.s1.type = netcat
a1.sources.s1.bind = 0.0.0.0
a1.sources.s1.port = 44444

# Bộ đệm: Memory Channel
a1.channels.c1.type = memory
a1.channels.c1.capacity = 1000

# Sink: Kafka Sink đẩy vào topic user-clicks
a1.sinks.k1.type = org.apache.flume.sink.kafka.KafkaSink
a1.sinks.k1.kafka.bootstrap.servers = kafka_broker:9092
a1.sinks.k1.kafka.topic = user-clicks
a1.sinks.k1.kafka.flumeBatchSize = 20

# Kết nối
a1.sources.s1.channels = c1
a1.sinks.k1.channel = c1
```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Phân tích sự đánh đổi (trade-off) giữa việc tăng số lượng Partitions cho một Topic trong Kafka.
- **Trả lời:**
  - *Ưu điểm:* Tăng số lượng Partitions cho phép nhiều Consumer trong cùng 1 nhóm đọc song song, tăng băng thông thông lượng (Throughput) tối đa của hệ thống.
  - *Gánh nặng (Trade-off):*
    1. Tiêu tốn nhiều bộ nhớ RAM và File Handles trên Broker (mỗi Partition là một thư mục chứa các file log mở).
    2. Tăng thời gian bầu cử Leader khi một Broker bị sập (ZooKeeper mất nhiều thời gian hơn để failover hàng ngàn Partition).
    3. Tăng độ trễ đồng bộ dữ liệu giữa các bản sao (Replication lag).

**Câu 16:** *(An/Ev)* Tại sao thứ tự của các tin nhắn chỉ được đảm bảo trong phạm vi của từng Partition riêng lẻ? Đề xuất cách sử dụng Message Key để giải quyết.
- **Trả lời:**
  - Kafka chỉ đảm bảo thứ tự tuyệt đối tuần tự (FIFO) bên trong **từng Partition** vì các Partition được phân phối và xử lý độc lập trên các Broker khác nhau, không có cơ chế đồng bộ thứ tự giữa chúng.
  - *Giải pháp Message Key:* Khi gửi tin nhắn, Producer cung cấp một khóa định danh (ví dụ `key = user_id`). Kafka dùng thuật toán Hash: `hash(key) % total_partitions`. Toàn bộ các sự kiện của cùng một `user_id` luôn được định tuyến vào duy nhất một Partition, đảm bảo thứ tự thời gian của khách hàng đó được bảo toàn.

**Câu 17:** *(An/Ev)* Giải thích cơ chế hoạt động của Consumer Group. Điều gì xảy ra khi số lượng Consumers lớn hơn số lượng Partitions? Node Consumer thừa ra sẽ hoạt động như thế nào?
- **Trả lời:**
  - Mỗi Partition tại một thời điểm chỉ được đọc bởi duy nhất 1 Consumer trong cùng 1 Consumer Group.
  - Khi số Consumers > số Partitions (ví dụ 4 Consumers đọc 3 Partitions): Consumer thứ 4 sẽ rơi vào trạng thái **nhàn rỗi (Idle / Standby)**. Node thừa này đóng vai trò dự phòng nóng; khi 1 trong 3 Consumer chính bị chết, cơ chế **Rebalance** sẽ tự động chuyển giao Partition cho Consumer nhàn rỗi tiếp tục đọc, đảm bảo không gián đoạn dịch vụ.

**Câu 18:** *(An/Ev)* Nếu 1 Broker chứa Leader Partition bị sập nguồn đột ngột, Kafka sẽ xử lý thế nào để đảm bảo hệ thống không bị gián đoạn và dữ liệu không bị mất mát? Giải thích ISR.
- **Trả lời:**
  - Khi Broker chứa Leader Partition bị sập, ZooKeeper phát hiện mất heartbeat. Một trong các Follower Replicas nằm trong danh sách **ISR (In-Sync Replicas)** sẽ ngay lập tức được bầu làm Leader mới mà không làm gián đoạn việc đọc/ghi.
  - **ISR (In-Sync Replicas):** Là tập hợp các Broker bản sao đang đồng bộ hoàn toàn với Leader Partition (không bị trễ offset quá thời gian quy định `replica.lag.time.max.ms`). Chỉ các node trong ISR mới có quyền được bầu làm Leader mới để đảm bảo không mất mát dữ liệu.

**Câu 19:** *(An/Ev)* Phản biện đề xuất: "Sử dụng Apache Kafka làm cơ sở dữ liệu chính thay thế cho các hệ thống như MySQL hay HDFS."
- **Trả lời:**
  - Đề xuất đó vi phạm nguyên lý kiến trúc vì các hạn chế lớn của Kafka:
    1. *Không hỗ trợ truy vấn ngẫu nhiên linh hoạt:* Kafka là log tuần tự (Append-only log), không hỗ trợ `SELECT ... WHERE ... JOIN` phức tạp như MySQL hay Spark trên HDFS.
    2. *Chi phí lưu trữ dài hạn rất đắt đỏ:* Kafka tối ưu trên ổ cứng tốc độ cao/RAM để phục vụ streaming thời gian thực. Lưu trữ dữ liệu lịch sử hàng chục năm (Petabytes) trên Kafka sẽ tốn kém gấp nhiều lần so với Data Lake (S3/HDFS).

**Câu 20:** *(An/Ev)* Thiết kế cấu trúc Topic, số lượng Partitions và cách tổ chức các Consumer Groups cho một công ty Fintech xử lý 50,000 giao dịch/giây với độ trễ dưới 100ms.
- **Trả lời:**
  - *Topic:* `fintech-payment-events`.
  - *Số lượng Partitions:* Cấu hình khoảng **50 - 60 Partitions** (mỗi Partition xử lý ~1,000 TPS là ngưỡng an toàn tối ưu).
  - *Message Key:* Sử dụng `key = customer_account_id` để mọi giao dịch của cùng một tài khoản luôn vào cùng một Partition theo đúng thứ tự thời gian.
  - *Consumer Groups:*
    + `fraud-detection-group` gồm 50-60 worker instances chạy Flink/Spark Streaming phân tích luật gian lận thời gian thực.
    + `audit-storage-group` gồm các worker đọc và ghi dữ liệu về HDFS/Lakehouse độc lập mà không ảnh hưởng tốc độ nhóm phát hiện gian lận.
---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
- **Điểm đánh giá:** **10/10**
- **Nhận xét:** Bài làm xuất sắc, nắm vững toàn bộ kiến trúc lõi của Apache Kafka (Producer, Consumer, Topic, Partition, Broker, ZooKeeper/KRaft). Các câu lệnh Docker CLI, cấu hình Flafka và sơ đồ phân bổ Consumer Group đều rất chuẩn xác. Lập luận phân tích về thứ tự tin nhắn và ISR đạt độ sâu học thuật cao.

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** *Khi một Consumer trong Consumer Group bị sự cố và dừng hoạt động đột ngột, cơ chế Rebalance diễn ra như thế nào và làm thế nào để hạn chế hiện tượng 'Stop-the-world' ảnh hưởng đến toàn bộ các Consumer khác trong nhóm?*
- **Trả lời:** *Khi Consumer gặp sự cố không gửi Heartbeat định kỳ về Group Coordinator, Coordinator sẽ kích hoạt quá trình Rebalance để phân bổ lại các Partition cho các Consumer còn lại. Để giảm thiểu tác động gián đoạn, từ Kafka 2.4+ đã áp dụng giao thức **Cooperative Sticky Assignor** (Incremental Cooperative Rebalancing). Cơ chế này chỉ thu hồi và phân bổ lại duy nhất Partition của Consumer bị lỗi, trong khi các Consumer khác vẫn tiếp tục đọc dữ liệu từ các Partition không bị ảnh hưởng bình thường mà không phải dừng lại toàn bộ.*

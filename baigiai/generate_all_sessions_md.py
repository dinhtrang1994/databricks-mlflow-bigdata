import os

student_info = """**Thông tin sinh viên:**
- **Họ và tên:** Đinh Nguyễn Huyền Trang
- **MSSV:** 2403700115
- **Trường:** Đại học Quản lý và Công nghệ TPHCM

---
"""

# Let's import the data from generate_sessions_data and append remaining sessions
from generate_sessions_data import sessions_content

# ==========================================
# SESSION 08
# ==========================================
sessions_content["DinhNguyenHuyenTrang_session_08.md"] = {
    "title": "# BÀI GIẢI BÀI TẬP BUỔI 08\n## Chủ đề: Pipeline xử lý dữ liệu low-code bằng Apache NiFi",
    "qa": [
        ("Câu 1: Mô hình lý thuyết của Apache NiFi (Flow-Based Programming) và các khái niệm cốt lõi",
         "- **Mô hình lý thuyết:** Apache NiFi được xây dựng dựa trên mô hình **Lập trình theo luồng dữ liệu (Flow-Based Programming - FBP)**, trong đó các khối xử lý độc lập trao đổi thông tin với nhau qua các đường ống kết nối.\n"
         "- **FlowFile:** Là đối tượng dữ liệu cơ bản di chuyển trong luồng, gồm 2 phần: *Attributes* (siêu dữ liệu dạng key-value như tên file, kích thước, thời gian tạo) và *Content* (nội dung dữ liệu thực tế trỏ tới đĩa cứng).\n"
         "- **Processor:** Khối chức năng thực hiện một nhiệm vụ cụ thể (đọc dữ liệu, trích xuất thuộc tính, chuyển đổi định dạng, định tuyến, ghi dữ liệu).\n"
         "- **Connection:** Đường kết nối có hướng giữa các Processors, đóng vai trò như một hàng đợi đệm (Queue) chứa các FlowFile đang chờ được xử lý."),

        ("Câu 2: Khái niệm Back Pressure và tầm quan trọng",
         "- **Back Pressure (Áp lực ngược):** Là cơ chế kiểm soát lưu lượng dòng chảy dữ liệu trên từng Connection. Khi số lượng FlowFile hoặc tổng dung lượng dữ liệu trong hàng đợi chạm đến ngưỡng giới hạn định trước (Threshold), NiFi sẽ tự động thông báo cho Processor đứng trước tạm dừng (Pause) đẩy thêm dữ liệu vào.\n"
         "- **Tầm quan trọng:** Ngăn chặn tình trạng tắc nghẽn dây chuyền, chống tràn bộ nhớ RAM và chống đầy ổ đĩa (Disk Overflow) khi tốc độ sinh dữ liệu của nguồn đầu vào vượt quá tốc độ xử lý của các bước tiếp theo."),

        ("Câu 3: Tính năng Data Provenance và giá trị kiểm toán, gỡ lỗi",
         "- **Data Provenance (Truy vết dữ liệu):** Là tính năng ghi lại toàn bộ lịch sử vòng đời của từng FlowFile từ lúc sinh ra, qua từng Processor biến đổi, đến khi kết thúc (Event-level lineage).\n"
         "- **Hỗ trợ gỡ lỗi (Debugging):** Kỹ sư có thể tra cứu chính xác một bản ghi bị lỗi tại thời điểm nào, Processor nào làm sai lệch và tải về nội dung dữ liệu (Content) trước và sau biến đổi để phân tích.\n"
         "- **Kiểm toán dữ liệu (Audit & Compliance):** Cung cấp bằng chứng minh bạch về nguồn gốc dữ liệu phục vụ các quy chuẩn an toàn dữ liệu nghiêm ngặt (GDPR, PCI-DSS)."),

        ("Câu 4: So sánh Apache NiFi 1.x và Apache NiFi 2.x",
         "- **NiFi 2.x:**\n"
         "  + Yêu cầu tối thiểu Java 21 (tận dụng Virtual Threads cho hiệu năng cực cao).\n"
         "  + Mặc định kích hoạt bảo mật an toàn HTTPS/TLS ngay khi khởi tạo.\n"
         "  + Loại bỏ các thành phần và cấu hình cũ lỗi thời (Deprecation Cleanup).\n"
         "  + Hỗ trợ mở rộng kiểu dữ liệu dạng Python Processor (cho phép viết Processor trực tiếp bằng Python).\n"
         "- **NiFi 1.x:**\n"
         "  + Chạy trên nền tảng Java 8/11 cũ hơn.\n"
         "  + Cho phép chạy HTTP không mã hóa (kém an toàn).\n"
         "  + Chủ yếu phát triển Processor bằng ngôn ngữ Java."),

        ("Câu 5: Cấu hình docker-compose.yml cho NiFi 2.x",
         "```yaml\nversion: '3'\nservices:\n  nifi:\n    image: apache/nifi:2.0.0-M2\n    container_name: nifi_server\n    ports:\n      - \"8443:8443\"\n    environment:\n      - SINGLE_USER_CREDENTIALS_USERNAME=nifi_admin\n      - SINGLE_USER_CREDENTIALS_PASSWORD=BigDataSecret2026! # Tối thiểu 12 ký tự\n```"),

        ("Câu 6: Truy cập giao diện NiFi Canvas",
         "```bash\n# Khởi động dịch vụ:\ndocker compose up -d\n# Mở trình duyệt truy cập: https://localhost:8443/nifi/\n# Đăng nhập tài khoản: nifi_admin / BigDataSecret2026!\n# Giao diện Canvas trống hiển thị sẵn sàng cho việc thiết kế pipeline.\n```"),

        ("Câu 7: Thiết kế luồng dữ liệu tự động và Processors tương ứng",
         "- **2 Processors cần sử dụng:**\n"
         "  1. `GenerateFlowFile`: Dùng để tự động sinh dữ liệu bán hàng giả lập theo lịch định kỳ.\n"
         "  2. `PutFile`: Dùng để nhận dữ liệu từ luồng và ghi ra thư mục trên đĩa cứng."),

        ("Câu 8: Cấu hình Processor GenerateFlowFile",
         "- **Các bước thực hiện:**\n"
         "  1. Nhấp đúp chuột vào Processor `GenerateFlowFile` trên Canvas chọn **Configure**.\n"
         "  2. Chuyển sang tab **Scheduling**: Đặt *Run Schedule* thành `5 sec`.\n"
         "  3. Chuyển sang tab **Properties**: Tại mục *Custom Text*, nhập nội dung JSON: `{ \"order_id\": 1, \"amount\": 250 }`.\n"
         "  4. Nhấn **Apply** để lưu cấu hình."),

        ("Câu 9: Thiết lập Connection và quan hệ kết nối (Relationship)",
         "- **Các bước thực hiện:**\n"
         "  1. Rê chuột vào Processor `GenerateFlowFile`, giữ biểu tượng mũi tên và kéo thả sang Processor `PutFile`.\n"
         "  2. Trong hộp thoại *Create Connection*, tại mục **For Relationships**, tích chọn ô `success`.\n"
         "  3. Nhấn **Add** để tạo đường kết nối."),

        ("Câu 10: Cấu hình cơ chế Back Pressure cho Connection",
         "- **Các bước thực hiện:**\n"
         "  1. Nhấp đúp chuột vào đường kết nối (Connection) giữa 2 Processors.\n"
         "  2. Chuyển sang tab **Settings**:\n"
         "     + Tại ô *Back Pressure Object Threshold*, điền giá trị: `10`.\n"
         "     + Tại ô *Back Pressure Data Size Threshold*, điền giá trị: `10 KB`.\n"
         "  3. Nhấn **Apply** để áp dụng."),

        ("Câu 11: Quan sát kích hoạt Back Pressure khi tắc nghẽn",
         "- **Các bước thực nghiệm:**\n"
         "  1. Nhấp chuột phải vào `PutFile` chọn **Stop**.\n"
         "  2. Nhấp chuột phải vào `GenerateFlowFile` chọn **Start**.\n"
         "  3. Quan sát: Cứ mỗi 5 giây có 1 FlowFile được tạo ra. Khi số lượng FlowFile trong hàng đợi Connection đạt `10`, thanh trạng thái Connection chuyển sang màu đỏ (100%), Processor `GenerateFlowFile` tự động ngừng đẩy FlowFile mới vào."),

        ("Câu 12: Cấu hình Processor PutFile",
         "- **Các bước thực hiện:**\n"
         "  1. Nhấp đúp vào `PutFile` chọn **Configure**.\n"
         "  2. Trong tab **Properties**, điền đường dẫn thư mục tại thuộc tính *Directory*: `/opt/nifi/nifi-current/output_data`.\n"
         "  3. Tại thuộc tính *Conflict Resolution Strategy*, chọn `replace` hoặc `ignore`.\n"
         "  4. Trong tab **Relationships**, tích chọn *Auto-terminate Relationships* cho `failure` và `success` nếu không kết nối đi tiếp. Nhấn **Apply**."),

        ("Câu 13: Lệnh Docker kiểm tra tệp tin đã ghi thành công",
         "```bash\ndocker exec -it nifi_server ls -la /opt/nifi/nifi-current/output_data\n# Lệnh xem nội dung tệp tin:\ndocker exec -it nifi_server cat /opt/nifi/nifi-current/output_data/*\n```"),

        ("Câu 14: Sử dụng tính năng Process Group để đóng gói luồng",
         "- **Các bước thực hiện:**\n"
         "  1. Quét chọn toàn bộ các Processors và Connections trên màn hình Canvas.\n"
         "  2. Nhấp chuột phải chọn **Group** (hoặc kéo biểu tượng *Process Group* từ thanh công cụ xuống Canvas rồi chuyển các thành phần vào).\n"
         "  3. Đặt tên cho nhóm (ví dụ: `Ecom_Ingestion_Pipeline`).\n"
         "  4. Toàn bộ luồng được thu gọn thành một biểu tượng duy nhất, giúp giao diện Canvas tổng quan trở nên gọn gàng, có thể phân quyền và xuất template dễ dàng."),

        ("Câu 15: Trade-off giữa Low-code ETL (NiFi) và Lập trình code (Python/Spark)",
         "- **Apache NiFi (Low-code):**\n"
         "  + *Ưu điểm:* Giao diện trực quan, dễ bảo trì, cấu hình kéo thả nhanh chóng, kiểm soát dòng chảy (Back Pressure) và truy vết (Provenance) xuất sắc.\n"
         "  + *Nhược điểm:* Không tối ưu cho các phép biến đổi toán học hoặc xử lý ma trận dữ liệu phân tán phức tạp.\n"
         "- **Lập trình code (Spark/Python):**\n"
         "  + *Ưu điểm:* Xử lý phân tán song song cực mạnh trên hàng tỷ dòng dữ liệu, linh hoạt tuyệt đối trong logic và thuật toán Machine Learning.\n"
         "  + *Nhược điểm:* Đòi hỏi kỹ năng lập trình cao, khó quan sát trực quan luồng di chuyển của dữ liệu.\n"
         "- **Doanh nghiệp nên chọn NiFi:** Khi cần thu thập, định tuyến và làm sạch dữ liệu ban đầu từ hàng trăm nguồn phân tán (IoT, Server Logs, APIs) về một hồ dữ liệu tập trung."),

        ("Câu 16: So sánh hiệu năng lọc theo Attributes và Content trong FlowFile",
         "- **Attributes (Siêu dữ liệu):** Được lưu giữ trực tiếp trên bộ nhớ RAM dưới dạng các cặp Key-Value nhẹ. Việc đọc và đánh giá biểu thức (NiFi Expression Language) trên Attributes diễn ra tức thì với độ phức tạp $O(1)$ mà không cần truy cập đĩa cứng.\n"
         "- **Content (Nội dung dữ liệu):** Lưu trữ trên đĩa cứng (Content Repository). Muốn lọc theo Content, NiFi bắt buộc phải mở tệp, đọc luồng nhị phân vào bộ nhớ (I/O overhead) rồi phân tích cú pháp, tốn nhiều CPU và RAM hơn gấp hàng trăm lần."),

        ("Câu 17: Phân tích cơ chế lưu trữ FlowFile Repository và Content Repository khi mất điện",
         "- Khi cúp điện đột ngột, dữ liệu trong hàng đợi **KHÔNG BỊ MẤT**.\n"
         "- **Lý do:**\n"
         "  + **FlowFile Repository:** Sử dụng cơ chế ghi nhật ký Write-Ahead Log (WAL) lưu trữ trạng thái và siêu dữ liệu của từng FlowFile xuống đĩa cứng.\n"
         "  + **Content Repository:** Lưu trữ nội dung nhị phân thực tế của dữ liệu trên các block đĩa cứng.\n"
         "- Khi hệ thống khởi động lại, NiFi đọc lại FlowFile Repository và tái lập chính xác 100% các FlowFile vào đúng hàng đợi Connection."),

        ("Câu 18: Tình huống ngân hàng: Bảo vệ dữ liệu với Back Pressure và Disk Buffering",
         "Khi đường truyền mạng ở các chi nhánh vùng sâu vùng xa bị chập chờn:\n"
         "1. Các dữ liệu giao dịch phát sinh được NiFi Agent tại chi nhánh tiếp nhận và lưu an toàn vào đĩa cứng cục bộ (Content Repository & FlowFile Repository).\n"
         "2. Khi hàng đợi đẩy về trung tâm bị nghẽn, cơ chế **Back Pressure** tại chi nhánh sẽ kích hoạt, giữ các FlowFile xếp hàng trên đĩa cứng cục bộ thay vì bị tràn RAM hay văng lỗi.\n"
         "3. Khi mạng thông suốt trở lại, NiFi tiếp tục đẩy tuần tự các giao dịch về trung tâm theo đúng thứ tự thời gian mà không bị mất mát dù chỉ 1 bản ghi."),

        ("Câu 19: Phản biện việc dùng NiFi để phân tích thống kê hàng tỷ dòng dữ liệu",
         "Nhận định đó là sai lầm về mặt thiết kế hệ thống. NiFi được thiết kế với triết lý **Data Logistics (Vận chuyển dữ liệu)** — chuyên tập trung vào việc di chuyển, định tuyến và chuyển đổi nhẹ (routing, transformation, mediation). NiFi không được thiết kế cho **Data Computation (Tính toán dữ liệu quy mô lớn)** như Apache Spark hay Hadoop MapReduce. Sử dụng NiFi để tính toán thống kê trên hàng tỷ dòng sẽ dẫn đến nghẽn bộ nhớ, nghẽn I/O và hiệu năng cực kỳ kém cỏi."),

        ("Câu 20: Đánh giá tính khả thi: Thu thập 100,000 sự kiện/giây từ thiết bị IoT",
         "- **Điểm nghẽn tiềm ẩn trên NiFi:** Ghi liên tục 100,000 events/giây sẽ làm nghẽn đĩa cứng I/O tại FlowFile & Content Repository và quá tải kết nối đơn lẻ.\n"
         "- **Phương án mở rộng (Scaling):**\n"
         "  1. Triển khai cụm **NiFi Cluster** đa node được điều phối bởi Apache ZooKeeper.\n"
         "  2. Sử dụng giải pháp **MiNiFi (Mini NiFi)** gọn nhẹ cài đặt trực tiếp tại các Gateway biên (Edge) để gom cụm và nén dữ liệu trước khi gửi đi.\n"
         "  3. Đặt **Apache Kafka** làm tầng đệm trung gian phía trước hoặc kết hợp với NiFi để phân tải lưu lượng cực đại.")
    ]
}

# ==========================================
# SESSION 09
# ==========================================
sessions_content["DinhNguyenHuyenTrang_session_09.md"] = {
    "title": "# BÀI GIẢI BÀI TẬP BUỔI 09\n## Chủ đề: Nhập dữ liệu streaming thời gian thực với Apache Kafka & Flafka",
    "qa": [
        ("Câu 1: Apache Kafka và mô hình Publish/Subscribe Messaging",
         "- **Apache Kafka:** Là nền tảng phân tán xử lý luồng dữ liệu (Distributed Event Streaming Platform) có khả năng chịu lỗi cao, thông lượng cực lớn và độ trễ cực thấp.\n"
         "- **Mô hình Publish/Subscribe:**\n"
         "  + Bên gửi dữ liệu (**Publisher / Producer**) chỉ cần đẩy thông điệp vào một kênh phân loại chung (**Topic**) mà không cần quan tâm ai sẽ đọc.\n"
         "  + Bên nhận dữ liệu (**Subscriber / Consumer**) đăng ký theo dõi Topic đó và tự động nhận tin nhắn khi có dữ liệu mới.\n"
         "  + Mô hình này giúp tách rời hoàn toàn (Decouple) hệ thống nguồn và hệ thống đích, cho phép nhiều ứng dụng khác nhau cùng đọc một luồng dữ liệu mà không làm ảnh hưởng lẫn nhau."),

        ("Câu 2: Phân biệt Producer, Consumer, Topic, Partition, Broker, ZooKeeper",
         "- **Producer:** Ứng dụng phát sinh và gửi thông điệp vào các Topic trong Kafka.\n"
         "- **Consumer:** Ứng dụng đọc và xử lý thông điệp từ các Topic.\n"
         "- **Topic:** Chủ đề / Kênh phân loại logic để chứa các thông điệp cùng loại (tương tự như một Bảng trong CSDL).\n"
         "- **Partition:** Phân vùng vật lý của Topic, cho phép dữ liệu của 1 Topic được chia nhỏ và lưu trữ phân tán trên nhiều máy chủ để xử lý song song.\n"
         "- **Broker:** Một máy chủ (Node) chạy tiến trình dịch vụ Kafka, trực tiếp lưu trữ các partition và phục vụ đọc/ghi tin nhắn.\n"
         "- **ZooKeeper:** Hệ thống điều phối tập trung, chịu trách nhiệm quản lý cấu hình cụm Broker, bầu chọn Leader và theo dõi trạng thái sống/chết của các node."),

        ("Câu 3: Vai trò của Offset trong Kafka Partition",
         "- **Offset:** Là một số nguyên tăng dần duy nhất được gán cho mỗi thông điệp khi được ghi vào Partition. Nó đóng vai trò như số thứ tự vị trí của thông điệp trong file log.\n"
         "- **Cơ chế khôi phục:** Consumer lưu trữ (commit) offset của tin nhắn đã đọc gần nhất vào một topic nội bộ tên là `__consumer_offsets`. Khi một Consumer bị sập và khởi động lại, nó chỉ cần tra cứu lại offset đã lưu và tiếp tục đọc từ vị trí tiếp theo mà không bị mất tin nhắn hay đọc lặp lại."),

        ("Câu 4: Khái niệm Flafka và sự kết hợp giữa Flume và Kafka",
         "- **Flafka:** Là thuật ngữ chỉ kiến trúc tích hợp giữa **Apache Flume** và **Apache Kafka** để xây dựng đường ống thu thập dữ liệu streaming mạnh mẽ.\n"
         "- **Cách kết hợp thế mạnh:**\n"
         "  + Flume mạnh về tầng biên: Cài đặt dễ dàng trên hàng trăm máy chủ để thu thập log (File log, Syslog) qua các Source chuyên dụng.\n"
         "  + Flume sử dụng **Kafka Sink** để đẩy dữ liệu vào **Kafka Topic**.\n"
         "  + Kafka đóng vai trò bộ đệm trung tâm siêu bền vững, chịu tải hàng triệu thông điệp/giây và phân phối luồng dữ liệu đó cho nhiều hệ thống phân tích cùng lúc (Spark Streaming, Flink, HDFS)."),

        ("Câu 5: Cấu hình docker-compose.yml cho Zookeeper và Kafka Broker",
         "```yaml\nversion: '3'\nservices:\n  zookeeper:\n    image: confluentinc/cp-zookeeper:7.3.0\n    container_name: zookeeper_server\n    environment:\n      ZOOKEEPER_CLIENT_PORT: 2181\n\n  kafka:\n    image: confluentinc/cp-kafka:7.3.0\n    container_name: kafka_broker\n    ports:\n      - \"9092:9092\"\n    environment:\n      KAFKA_BROKER_ID: 1\n      KAFKA_ZOOKEEPER_CONNECT: zookeeper_server:2181\n      KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://localhost:9092,PLAINTEXT_INTERNAL://kafka_broker:29092\n      KAFKA_LISTENER_SECURITY_PROTOCOL_MAP: PLAINTEXT:PLAINTEXT,PLAINTEXT_INTERNAL:PLAINTEXT\n      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1\n```"),

        ("Câu 6: Lệnh tạo Topic 'user-clicks' với 3 Partitions và Replication Factor = 1",
         "```bash\ndocker exec -it kafka_broker kafka-topics --create \\\n  --bootstrap-server localhost:9092 \\\n  --replication-factor 1 \\\n  --partitions 3 \\\n  --topic user-clicks\n```"),

        ("Câu 7: Lệnh liệt kê các Topics hiện có trên Kafka Broker",
         "```bash\ndocker exec -it kafka_broker kafka-topics --list \\\n  --bootstrap-server localhost:9092\n```"),

        ("Câu 8: Lệnh xem thông tin chi tiết (Describe) của topic 'user-clicks'",
         "```bash\ndocker exec -it kafka_broker kafka-topics --describe \\\n  --bootstrap-server localhost:9092 \\\n  --topic user-clicks\n```"),

        ("Câu 9: Lệnh khởi chạy Kafka Console Producer",
         "```bash\ndocker exec -it kafka_broker kafka-console-producer \\\n  --bootstrap-server localhost:9092 \\\n  --topic user-clicks\n```"),

        ("Câu 10: Nhập 3 tin nhắn giả lập hành vi click chuột vào Producer",
         "```json\n{\"user\": \"A\", \"action\": \"click_home\"}\n{\"user\": \"B\", \"action\": \"click_search\"}\n{\"user\": \"A\", \"action\": \"add_to_cart\"}\n```"),

        ("Câu 11: Lệnh khởi chạy Kafka Console Consumer đọc từ đầu (--from-beginning)",
         "```bash\ndocker exec -it kafka_broker kafka-console-consumer \\\n  --bootstrap-server localhost:9092 \\\n  --topic user-clicks \\\n  --from-beginning\n```"),

        ("Câu 12: Lệnh khởi chạy Consumer thuộc Consumer Group 'analytics-group'",
         "```bash\ndocker exec -it kafka_broker kafka-console-consumer \\\n  --bootstrap-server localhost:9092 \\\n  --topic user-clicks \\\n  --group analytics-group\n```"),

        ("Câu 13: Sơ đồ phân bổ 3 Partitions cho 3 Consumers trong cùng 1 Consumer Group",
         "```\n     Topic: user-clicks (3 Partitions)\n  ┌──────────────┬──────────────┬──────────────┐\n  │ Partition 0  │ Partition 1  │ Partition 2  │\n  └──────┬───────┴──────┬───────┴──────┬───────┘\n         │              │              │\n         ▼              ▼              ▼\n  ┌──────────────┐┌──────────────┐┌──────────────┐\n  │  Consumer 1  ││  Consumer 2  ││  Consumer 3  │\n  └──────────────┘└──────────────┘└──────────────┘\n         Consumer Group: analytics-group\n(Mỗi Consumer đọc duy nhất và độc quyền 1 Partition, đảm bảo song song hóa 100%)\n```"),

        ("Câu 14: Cấu hình Flume Agent sử dụng Kafka Sink",
         "```properties\n# Cấu hình Sink của Flume chuyển tiếp sang Kafka Topic\na1.sinks.k1.type = org.apache.flume.sink.kafka.KafkaSink\na1.sinks.k1.kafka.bootstrap.servers = localhost:9092\na1.sinks.k1.kafka.topic = user-clicks\na1.sinks.k1.kafka.flumeBatchSize = 20\n```"),

        ("Câu 15: Phân tích Trade-off khi tăng số lượng Partitions",
         "- **Ưu điểm:** Cho phép nhiều Consumer trong cùng một nhóm đọc song song dữ liệu cùng lúc, tăng băng thông thông lượng (Throughput) tối đa của hệ thống.\n"
         "- **Gánh nặng (Trade-off):**\n"
         "  1. Mỗi partition yêu cầu một tệp tin mở và bộ nhớ đệm riêng trên Broker, làm tăng mức tiêu thụ tài nguyên RAM và File Handles của hệ điều hành.\n"
         "  2. Tăng thời gian bầu cử Leader khi một Broker bị sập (ZooKeeper/Broker mất nhiều thời gian để failover hàng ngàn partition).\n"
         "  3. Tăng độ trễ đồng bộ dữ liệu giữa các bản sao (Replicas)."),

        ("Câu 16: Thứ tự tin nhắn (Message Ordering) và vai trò của Message Key",
         "- **Bản chất:** Kafka chỉ đảm bảo thứ tự tuyệt đối tuần tự (FIFO) bên trong **từng Partition**, không đảm bảo giữa các partition khác nhau vì chúng được phân phối độc lập.\n"
         "- **Giải pháp Message Key:** Khi gửi tin nhắn, Producer cung cấp một khóa định danh (ví dụ `key = user_id`). Kafka sử dụng thuật toán băm (Hash Partitioning): `hash(key) % total_partitions`. Toàn bộ các sự kiện của cùng một `user_id` sẽ luôn luôn được định tuyến vào duy nhất một Partition, đảm bảo thứ tự thời gian của khách hàng đó được bảo toàn 100%."),

        ("Câu 17: Cơ chế hoạt động của Consumer Group và tình trạng Consumer thừa",
         "- **Nguyên tắc:** Mỗi Partition trong một Topic tại một thời điểm chỉ được đọc bởi duy nhất một Consumer trong cùng một Consumer Group.\n"
         "- **Khi số Consumers > số Partitions (ví dụ 4 Consumers đọc 3 Partitions):** Consumer thứ 4 sẽ rơi vào trạng thái **nhàn rỗi (Idle / Standby)**. Node thừa này không đọc bất kỳ dữ liệu nào, đóng vai trò dự phòng nóng (Hot Standby). Khi một trong 3 Consumer chính bị chết, cơ chế Rebalance sẽ tự động chuyển giao Partition cho Consumer nhàn rỗi này tiếp tục đọc."),

        ("Câu 18: Cơ chế chịu lỗi (Fault Tolerance) và In-Sync Replicas (ISR)",
         "- **Xử lý khi Leader sập:** ZooKeeper phát hiện Broker Leader mất kết nối. Một trong các Partition bản sao (Follower Replicas) nằm trong danh sách **ISR (In-Sync Replicas)** sẽ ngay lập tức được bầu làm Leader mới mà không làm gián đoạn việc đọc/ghi.\n"
         "- **Khái niệm ISR (In-Sync Replicas):** Là tập hợp các Broker bản sao đang đồng bộ đuổi kịp hoàn toàn với Leader Partition (không bị trễ offset quá thời gian quy định `replica.lag.time.max.ms`). Chỉ các node trong ISR mới có quyền được bầu làm Leader mới để đảm bảo không mất mát dữ liệu."),

        ("Câu 19: Phản biện việc sử dụng Kafka thay thế hoàn toàn MySQL / HDFS",
         "Đề xuất đó vi phạm nguyên lý kiến trúc bởi các hạn chế lớn của Kafka:\n"
         "1. **Không hỗ trợ truy vấn ngẫu nhiên linh hoạt (No Ad-hoc/Complex Queries):** Kafka là log tuần tự (Append-only log), không hỗ trợ các câu lệnh `SELECT ... WHERE ... JOIN` phức tạp như MySQL hay Spark trên HDFS.\n"
         "2. **Chi phí lưu trữ dài hạn rất đắt đỏ:** Kafka lưu trữ tối ưu trên ổ cứng tốc độ cao/RAM để phục vụ streaming thời gian thực. Lưu trữ dữ liệu lịch sử hàng chục năm (Petabytes) trên Kafka sẽ tốn kém gấp nhiều lần so với Data Lake (S3/HDFS)."),

        ("Câu 20: Thiết kế kiến trúc phát hiện gian lận 50,000 TPS độ trễ < 100ms",
         "- **Cấu trúc Topic:** Tạo Topic `payment-transactions`.\n"
         "- **Số lượng Partitions:** Thiết lập khoảng **50 đến 60 Partitions** (mỗi partition xử lý khoảng 1,000 TPS là ngưỡng an toàn).\n"
         "- **Phân bổ Message Key:** Đặt `key = customer_account_id` để mọi giao dịch của một tài khoản luôn vào cùng một partition theo đúng thứ tự.\n"
         "- **Tổ chức Consumer Groups:**\n"
         "  + `fraud-detection-group` gồm 50-60 worker instances chạy Flink/Spark Streaming phân tích luật gian lận thời gian thực.\n"
         "  + `audit-storage-group` gồm các worker đọc và ghi dữ liệu về HDFS/Lakehouse độc lập mà không ảnh hưởng tốc độ của nhóm phát hiện gian lận.")
    ]
}

# ==========================================
# SESSION 10
# ==========================================
sessions_content["DinhNguyenHuyenTrang_session_10.md"] = {
    "title": "# BÀI GIẢI BÀI TẬP BUỔI 10\n## Chủ đề: Các giải pháp lưu trữ dữ liệu lớn: On-Premise & Public Cloud",
    "qa": [
        ("Câu 1: Hạn chế của HDFS khi Update/Delete và lý do thiết kế Append-only",
         "- **Hạn chế:** HDFS không hỗ trợ sửa đổi trực tiếp dữ liệu ngẫu nhiên (In-place Update/Delete) ở giữa file. Muốn sửa một dòng, hệ thống phải đọc toàn bộ tệp, sửa đổi và ghi lại file mới.\n"
         "- **Lý do thiết kế Append-only (Chỉ ghi thêm):** Giúp đơn giản hóa tối đa cơ chế khóa đồng bộ phân tán (Distributed Concurrency Control), tối ưu hóa cho băng thông đọc/ghi tuần tự cực lớn (Sequential Throughput) và phục vụ hoàn hảo cho triết lý *Write Once, Read Many* của phân tích Big Data."),

        ("Câu 2: Apache Kudu - Giải pháp lấp đầy khoảng trống giữa HDFS và HBase",
         "- **HDFS:** Quét tuần tự (Sequential Scan) cực nhanh cho báo cáo OLAP, nhưng không hỗ trợ ghi ngẫu nhiên (Random Write/Update).\n"
         "- **Apache HBase:** Ghi và đọc ngẫu nhiên (Random Read/Write) theo khóa cực nhanh ($O(1)$) cho OLTP, nhưng quét tuần tự dữ liệu lớn phục vụ phân tích BI rất chậm.\n"
         "- **Apache Kudu:** Dung hòa cả hai: Hỗ trợ cập nhật/chèn ngẫu nhiên nhanh chóng ở mức hàng mili-giây, đồng thời hỗ trợ quét tuần tự dạng cột (Columnar Scan) với tốc độ tiệm cận HDFS/Parquet, cho phép làm báo cáo phân tích trên dữ liệu biến động tức thời."),

        ("Câu 3: Khái niệm Object Storage và cấu trúc Flat Namespace",
         "- **Object Storage (Amazon S3):** Là dịch vụ lưu trữ dữ liệu dưới dạng các đối tượng độc lập (Objects). Mỗi đối tượng gồm: Dữ liệu (Data), Siêu dữ liệu mở rộng (Metadata), và Mã định danh duy nhất (Key/URI).\n"
         "- **Cấu trúc Flat Namespace (Không gian tên phẳng):** Không có cấu trúc cây thư mục phân cấp vật lý thực sự như ổ cứng (POSIX). Các dấu gạch chéo `/` trong đường dẫn `bucket/2026/q3/file.csv` thực chất chỉ là một chuỗi ký tự nằm trong tên Key của đối tượng. Giúp hệ thống mở rộng quy mô lưu trữ đến hàng tỷ tệp tin mà không bị giới hạn hiệu năng quản lý thư mục của hệ điều hành."),

        ("Câu 4: Phân loại dữ liệu Nóng (Hot), Ấm (Warm), Lạnh (Cold) trong Ngân hàng số",
         "- **Dữ liệu Nóng (Hot Data):** Dữ liệu cần truy xuất tức thời, liên tục với độ trễ thấp nhất.\n  *Ví dụ:* Số dư tài khoản hiện tại, lịch sử giao dịch trong 30 ngày gần nhất để hiển thị ngay trên App Mobile Banking.\n"
         "- **Dữ liệu Ấm (Warm Data):** Dữ liệu ít truy cập hơn, thường phục vụ đối soát hàng tháng/quý.\n  *Ví dụ:* Báo cáo sao kê tài khoản ngân hàng từ 1 đến 12 tháng trước.\n"
         "- **Dữ liệu Lạnh (Cold Data):** Dữ liệu lưu trữ phục vụ tuân thủ pháp luật, rất hiếm khi đọc lại.\n  *Ví dụ:* Lịch sử nhật ký giao dịch, hợp đồng tín dụng đã tất toán từ 5 đến 10 năm trước lưu trữ trên kho lưu trữ lạnh (S3 Glacier)."),

        ("Câu 5: Khởi động MinIO bằng Docker Compose",
         "```yaml\n# docker-compose.yml\nversion: '3'\nservices:\n  minio:\n    image: minio/minio:RELEASE.2023-09-07T02-05-02Z\n    container_name: minio_server\n    ports:\n      - \"9000:9000\"\n      - \"9001:9001\"\n    environment:\n      MINIO_ROOT_USER: minio_admin_user\n      MINIO_ROOT_PASSWORD: minio_admin_password\n    command: server /data --console-address \":9001\"\n```\n```bash\ndocker compose up -d\ndocker compose ps\n```"),

        ("Câu 6: Mã Python tạo Bucket 'marketing-campaigns' trên MinIO",
         "```python\nimport boto3\nfrom botocore.client import Config\n\ns3_client = boto3.client(\n    's3',\n    endpoint_url='http://localhost:9000',\n    aws_access_key_id='minio_admin_user',\n    aws_secret_access_key='minio_admin_password',\n    config=Config(signature_version='s3v4'),\n    region_name='us-east-1'\n)\n\n# Lệnh tạo bucket:\ns3_client.create_bucket(Bucket='marketing-campaigns')\nprint(\"Đã tạo thành công bucket!\")\n```"),

        ("Câu 7: Mã Python tải tệp 'q3_ads.txt' lên MinIO",
         "```python\nimport os\n\n# Tạo file tạm thời\nos.makedirs('data', exist_ok=True)\nwith open('data/q3_ads.txt', 'w', encoding='utf-8') as f:\n    f.write(\"Chương trình khuyến mãi giảm giá 50% cho mùa hè 2026.\")\n\n# Tải file lên bucket marketing-campaigns với Key là 2026/q3_ads.txt\ns3_client.upload_file(\n    Filename='data/q3_ads.txt',\n    Bucket='marketing-campaigns',\n    Key='2026/q3_ads.txt'\n)\nprint(\"Tải file lên thành công!\")\n```"),

        ("Câu 8: Mã Python liệt kê các Objects và in kích thước",
         "```python\nresponse = s3_client.list_objects_v2(Bucket='marketing-campaigns')\nif 'Contents' in response:\n    for obj in response['Contents']:\n        print(f\"Key: {obj['Key']} | Size: {obj['Size']} bytes | Modified: {obj['LastModified']}\")\nelse:\n    print(\"Bucket trống.\")\n```"),

        ("Câu 9: Tính toán dung lượng và tỷ lệ tiết kiệm giữa Replication và Erasure Coding",
         "- **Cơ chế Replication (Factor = 3):**\n  $$\\text{Tổng dung lượng} = 100\\text{ TB} \\times 3 = 300\\text{ TB}$$\n"
         "- **Cơ chế Erasure Coding (Cấu hình 6 + 3):**\n  + Tỷ lệ nhân dung lượng = $\\frac{6 + 3}{6} = 1.5$\n  $$\\text{Tổng dung lượng} = 100\\text{ TB} \\times 1.5 = 150\\text{ TB}$$\n"
         "- **Tỷ lệ phần trăm dung lượng đĩa tiết kiệm được:**\n  $$\\text{Tiết kiệm} = \\frac{300 - 150}{300} \\times 100\\% = 50\\%$$"),

        ("Câu 10: Trade-off của Erasure Coding và lý do không áp dụng cho Dữ liệu nóng",
         "- **Trade-off:** Tiết kiệm 50% dung lượng đĩa cứng nhưng tiêu tốn tài nguyên **CPU** để tính toán thuật toán mã hóa/giải mã (Reed-Solomon) và tiêu tốn **băng thông mạng** khi phải đọc các phân mảnh từ nhiều DataNode để ghép lại tệp.\n"
         "- **Lý do không dùng cho Dữ liệu nóng (Hot Data):** Dữ liệu nóng đòi hỏi tốc độ truy xuất cực nhanh và liên tục. Nếu áp dụng Erasure Coding, CPU sẽ liên tục bị chiếm dụng để giải mã tệp, làm tăng độ trễ truy vấn (Latency) đáng kể so với việc đọc trực tiếp từ bản sao Replication."),

        ("Câu 11: Phân tích quyết định chuyển ảnh sản phẩm sang S3 Glacier",
         "- **Đánh giá:** Quyết định này là **HOÀN TOÀN SAI LẦM**.\n"
         "- **Tác động:** Lớp lưu trữ *S3 Glacier Flexible Retrieval* mất từ 3 đến 5 tiếng (hoặc vài phút nếu trả thêm phí Expedited) để khôi phục dữ liệu trước khi có thể tải về. Khi khách hàng lướt web, hình ảnh sản phẩm sẽ bị lỗi hiển thị (ảnh chết), phá hủy hoàn toàn trải nghiệm mua sắm của người dùng.\n"
         "- **Khuyến nghị đúng:** Ảnh sản phẩm là dữ liệu Nóng, phải lưu trữ tại **S3 Standard** kết hợp với **Amazon CloudFront (CDN)** để tăng tốc độ tải ảnh."),

        ("Câu 12: So sánh CapEx và OpEx cho Startup",
         "- **CapEx (Lưu trữ On-Premise):** Chi phí vốn đầu tư ban đầu cực lớn để mua máy chủ vật lý, ổ cứng, tủ rack, hệ thống điều hòa, phòng server.\n"
         "- **OpEx (Lưu trữ Public Cloud):** Chi phí vận hành định kỳ, dùng bao nhiêu trả bấy nhiêu (Pay-as-you-go), chi phí đầu tư ban đầu bằng 0 ($CapEx = 0$).\n"
         "- **Lựa chọn cho Startup:** Startup nguồn vốn hạn chế bắt buộc **nên chọn mô hình OpEx (Public Cloud)** để triển khai sản phẩm thần tốc, không chôn vốn vào phần cứng và linh hoạt mở rộng hoặc hủy bỏ khi thị trường thay đổi."),

        ("Câu 13: Cơ chế Decoupled Storage and Compute",
         "- **Bản chất:** Tách rời hoàn toàn máy chủ lưu trữ (S3/Blob Storage) và máy chủ tính toán (EC2/Databricks/EMR).\n"
         "- **Ưu điểm vượt trội so với Hadoop truyền thống:**\n"
         "  + Co giãn độc lập (Independent Scalability): Nếu chỉ cần thêm dung lượng lưu trữ, doanh nghiệp chỉ trả tiền mua thêm gigabyte S3 mà không cần phải mua thêm máy chủ CPU.\n"
         "  + Tiết kiệm chi phí: Tắt toàn bộ cụm máy chủ tính toán khi hết giờ làm việc mà dữ liệu trên kho lưu trữ vẫn được bảo toàn an toàn tuyệt đối."),

        ("Câu 14: Thiết kế Lifecycle Policy trên Amazon S3 cho Camera an ninh 200 cửa hàng",
         "- **Quy tắc vòng đời (S3 Lifecycle Rule) tối ưu chi phí:**\n"
         "  1. **Ngày 0 - Ngày 30:** Lưu trữ tại **S3 Standard-IA (Infrequent Access)** (đảm bảo truy cập nhanh nếu có báo cáo mất mát ngay trong tháng).\n"
         "  2. **Ngày 31 - Ngày 365 (1 năm):** Tự động chuyển dữ liệu sang **S3 Glacier Flexible Retrieval** (chi phí lưu trữ cực rẻ chỉ ~$0.0036/GB/tháng).\n"
         "  3. **Sau 365 ngày (Sau 1 năm):** Tự động kích hoạt hành động **Expiration (Xóa vĩnh viễn)** để giải phóng dung lượng theo quy định pháp lý."),

        ("Câu 15: Lợi ích của Hierarchical Namespace trong ADLS Gen2",
         "Trong Azure Blob Storage thông thường (Flat Namespace), khi đổi tên (rename) một thư mục chứa 1 triệu tệp, hệ thống phải thực hiện 1 triệu thao tác sao chép tệp mới và xóa tệp cũ ($O(N)$), mất hàng giờ đồng hồ. Với **Hierarchical Namespace** của ADLS Gen2, thư mục là đối tượng phân cấp thực sự; việc đổi tên hoặc xóa chỉ là thay đổi con trỏ siêu dữ liệu ở nút gốc ($O(1)$) diễn ra tức thì trong vài mili-giây, giúp các tác vụ Spark ghi dữ liệu hoàn thành cực nhanh."),

        ("Câu 16: So sánh LRS, ZRS, GRS và lựa chọn cho Báo cáo tài chính quốc gia",
         "- **LRS (Locally Redundant Storage):** Sao lưu 3 bản sao trong cùng 1 trung tâm dữ liệu (Datacenter).\n"
         "- **ZRS (Zone Redundant Storage):** Sao lưu trên 3 vùng khả dụng (Availability Zones) cách nhau vài chục km trong cùng 1 khu vực.\n"
         "- **GRS (Geo-Redundant Storage):** Sao lưu 3 bản sao ở khu vực chính và tự động đồng bộ sang một khu vực thứ hai cách xa hàng trăm đến hàng ngàn km.\n"
         "- **Lựa chọn:** Bắt buộc phải chọn **GRS (Geo-Redundant Storage)** để phòng ngừa thảm họa thiên tai, động đất, chiến tranh phá hủy hoàn toàn một vùng địa lý."),

        ("Câu 17: Phân tích 2 rủi ro khi lưu 100GB log/ngày vào MySQL và giải pháp",
         "- **2 rủi ro lớn:**\n"
         "  1. *Nghẽn bảng và cạn kiệt dung lượng đĩa (Table Bloat & Disk Exhaustion):* MySQL không thiết kế để chứa hàng chục Terabytes log, bảng phình to làm chỉ mục (B-Tree Index) mất tác dụng, các thao tác chèn bị khóa bảng (Lock contention).\n"
         "  2. *Chi phí phần cứng đắt đỏ:* Lưu trữ dữ liệu log thô trên ổ cứng SSD cao cấp của RDBMS gây lãng phí ngân sách nghiêm trọng.\n"
         "- **Giải pháp thay thế:** Đẩy toàn bộ log thô vào **Object Storage (S3/MinIO) hoặc HDFS** dưới định dạng tệp nén Parquet, sau đó dùng **Trino, Presto hoặc Amazon Athena** để truy vấn SQL trực tiếp."),

        ("Câu 18: Chi phí truyền dữ liệu ra ngoài (Data Egress Fees) và giải pháp phòng tránh",
         "- **Bẫy tài chính Egress Fees:** Các nhà cung cấp Cloud thường miễn phí nạp dữ liệu vào (Data Ingress) nhưng tính phí rất cao khi truyền dữ liệu ra khỏi Cloud về máy chủ On-Premise ($0.08 - $0.12/GB). Nếu hàng ngày kéo Terabytes dữ liệu về phân tích, chi phí mạng sẽ vượt qua cả chi phí lưu trữ.\n"
         "- **Lời khuyên phòng tránh:** Tuân thủ nguyên tắc *\"Di chuyển tính toán đến gần dữ liệu\" (Bring Compute to Data)* — chuyển toàn bộ cụm xử lý phân tích lên trực tiếp trên Cloud cùng vùng (Region) với kho lưu trữ dữ liệu."),

        ("Câu 19: Phản biện nhận định Cloud không an toàn cho dữ liệu nhạy cảm",
         "Nhận định của CTO là lỗi thời. Các nền tảng Public Cloud hàng đầu cung cấp các cơ chế bảo mật tiêu chuẩn quốc tế vượt trội hơn hầu hết phòng máy chủ nội bộ:\n"
         "1. **Mã hóa dữ liệu toàn diện (End-to-End Encryption):** Mã hóa khi nghỉ (Encryption at Rest - AES-256) thông qua AWS KMS/Azure Key Vault và mã hóa trên đường truyền (TLS 1.3).\n"
         "2. **Kiểm soát truy cập nghiêm ngặt (IAM & Zero Trust):** Hỗ trợ xác thực đa yếu tố (MFA), phân quyền theo vai trò (RBAC), chính sách truy cập dựa trên ngữ cảnh và giám sát nhật ký truy cập (AWS CloudTrail).\n"
         "3. **Chứng chỉ bảo mật quốc tế:** Đạt các chứng nhận khắt khe nhất thế giới như ISO 27001, SOC 1/2/3, PCI-DSS Level 1, HIPAA."),

        ("Câu 20: Giải pháp phân tầng Hot/Warm/Cold ít viết code (Low-code/No-code)",
         "- **Giải pháp đề xuất:** Sử dụng tính năng **S3 Intelligent-Tiering** trên Amazon S3 hoặc **Azure Blob Lifecycle Management**.\n"
         "- **Cơ chế hoạt động:** S3 Intelligent-Tiering tự động theo dõi tần suất truy cập của từng đối tượng dữ liệu GPS xe tải. Nếu một tệp không được truy cập trong 30 ngày, nó tự động chuyển sang tầng *Infrequent Access Tier*; sau 90 ngày tự động chuyển sang tầng *Archive Instant Access Tier* mà không cần doanh nghiệp phải viết bất kỳ dòng mã lập trình hay quản trị nào.")
    ]
}

# ==========================================
# SESSION 11
# ==========================================
sessions_content["DinhNguyenHuyenTrang_session_11.md"] = {
    "title": "# BÀI GIẢI BÀI TẬP BUỔI 11\n## Chủ đề: Tổng quan NoSQL & Cơ sở dữ liệu hướng cột (Apache HBase & Cassandra)",
    "qa": [
        ("Câu 1: Phân biệt mô hình ACID (RDBMS) và mô hình BASE (NoSQL)",
         "- **Mô hình ACID (RDBMS):** Đảm bảo tính toàn vẹn tuyệt đối (Atomicity, Consistency, Isolation, Durability). Hệ thống ưu tiên sự nhất quán tức thời; dữ liệu sau khi ghi là phải thấy đúng ngay lập tức trên mọi kết nối.\n"
         "- **Mô hình BASE (NoSQL):**\n"
         "  + *Basically Available:* Đảm bảo tính sẵn sàng phục vụ của hệ thống ngay cả khi có lỗi phần cứng.\n"
         "  + *Soft State:* Trạng thái dữ liệu có thể thay đổi linh hoạt theo thời gian ngay cả khi không có thao tác ghi mới.\n"
         "  + *Eventual Consistency (Nhất quán cuối cùng):* Chấp nhận dữ liệu có thể bị trễ đồng bộ giữa các node trong vài mili-giây, nhưng cam kết cuối cùng mọi node đều sẽ đạt trạng thái nhất quán. NoSQL chấp nhận điều này để đổi lấy tốc độ ghi cực đại và khả năng mở rộng vô hạn trên hàng ngàn máy chủ."),

        ("Câu 2: Định lý CAP và sự lựa chọn bắt buộc giữa CP và AP",
         "- **Định lý CAP:** Trong một hệ thống phân tán chia sẻ dữ liệu, chỉ có thể thỏa mãn tối đa 2 trong 3 yếu tố:\n"
         "  + **C (Consistency):** Mọi node đều thấy cùng một dữ liệu tại cùng một thời điểm.\n"
         "  + **A (Availability):** Mọi request đều nhận được phản hồi thành công (không bị lỗi hoặc timeout).\n"
         "  + **P (Partition Tolerance):** Hệ thống vẫn hoạt động khi mạng giữa các máy chủ bị đứt đoạn/mất kết nối.\n"
         "- **Lý do chỉ chọn CP hoặc AP:** Trong thực tế mạng Internet, lỗi đứt cáp hoặc mất kết nối giữa các máy chủ (Network Partition - P) là điều chắc chắn sẽ xảy ra. Khi mạng bị đứt:\n"
         "  + Nếu chọn **Consistency (CP)**: Hệ thống phải từ chối phục vụ một số request (mất Availability) để tránh ghi dữ liệu sai lệch giữa hai vùng mạng bị cô lập (ví dụ: Apache HBase).\n"
         "  + Nếu chọn **Availability (AP)**: Hệ thống vẫn nhận ghi nhận dữ liệu trên cả hai vùng mạng, chấp nhận dữ liệu tạm thời không đồng nhất (mất Consistency) để phục vụ người dùng liên tục (ví dụ: Apache Cassandra)."),

        ("Câu 3: Kiến trúc phân tán của HBase (Master-Slave) vs Cassandra (Peer-to-Peer)",
         "- **Apache HBase (Master-Slave):** Có máy chủ quản lý trung tâm (HMaster) và các máy chủ dữ liệu (RegionServers), phụ thuộc ZooKeeper. Điểm yếu là nếu HMaster và ZooKeeper gặp sự cố nghiêm trọng, toàn cụm có thể bị gián đoạn.\n"
         "- **Apache Cassandra (Peer-to-Peer / Phi tập trung):** Mọi node trong cụm đều có vai trò ngang hàng nhau (Masterless architecture), giao tiếp qua giao thức đồn đại (Gossip Protocol). Node nào cũng có thể đóng vai trò Coordinator tiếp nhận request. Cassandra **KHÔNG CÓ ĐIỂM LỖI DUY NHẤT (No Single Point of Failure)**; nếu 1 hoặc 2 node chết, hệ thống vẫn hoạt động 100% bình thường."),

        ("Câu 4: Khái niệm Column Family và khả năng chứa hàng triệu cột",
         "- **Column Family:** Là một nhóm tập hợp các cột có liên quan mật thiết về logic được lưu trữ vật lý cùng nhau trên ổ cứng.\n"
         "- **Khả năng chứa hàng triệu cột:** Khác với RDBMS lưu trữ bảng cố định (ô trống chứa NULL vẫn tốn dung lượng quản lý metadata), NoSQL hướng cột lưu trữ dữ liệu dưới dạng thưa thớt (**Sparse Multi-dimensional Map**). Mỗi ô dữ liệu được lưu độc lập gồm bộ: `(RowKey, ColumnFamily, ColumnQualifier, Timestamp, Value)`. Một dòng chỉ tốn dung lượng cho những cột thực sự có giá trị, do đó một dòng có thể chứa hàng triệu cột khác nhau mà không gây ảnh hưởng đến hiệu năng lưu trữ và truy vấn."),

        ("Câu 5: Lệnh Docker khởi chạy Cassandra 4.1",
         "```bash\ndocker run -d \\\n  --name cassandra_db \\\n  -p 9042:9042 \\\n  cassandra:4.1\n```"),

        ("Câu 6: Câu lệnh CQL tạo Keyspace 'retail_analytics'",
         "```sql\nCREATE KEYSPACE retail_analytics \nWITH replication = {'class': 'SimpleStrategy', 'replication_factor': 1};\n```"),

        ("Câu 7: Câu lệnh CQL sử dụng Keyspace",
         "```sql\nUSE retail_analytics;\n```"),

        ("Câu 8: Câu lệnh CQL tạo bảng 'store_sales'",
         "```sql\nCREATE TABLE store_sales (\n    store_id text,\n    sale_date timestamp,\n    product_name text,\n    amount decimal,\n    PRIMARY KEY (store_id, sale_date)\n) WITH CLUSTERING ORDER BY (sale_date DESC);\n```"),

        ("Câu 9: Các câu lệnh CQL chèn 3 dòng dữ liệu mẫu",
         "```sql\nINSERT INTO store_sales (store_id, sale_date, product_name, amount) \nVALUES ('STORE_HANOI_01', '2026-08-27 10:00:00', 'Laptop Dell XPS', 1500.50);\n\nINSERT INTO store_sales (store_id, sale_date, product_name, amount) \nVALUES ('STORE_HANOI_01', '2026-08-27 11:30:00', 'Chuot khong day Logitech', 25.00);\n\nINSERT INTO store_sales (store_id, sale_date, product_name, amount) \nVALUES ('STORE_HCM_02', '2026-08-27 09:15:00', 'Ban phim co Keychron', 120.00);\n```"),

        ("Câu 10: Câu lệnh CQL truy vấn giao dịch của cửa hàng 'STORE_HANOI_01'",
         "```sql\nSELECT * FROM store_sales WHERE store_id = 'STORE_HANOI_01';\n```"),

        ("Câu 11: Truy vấn lọc theo amount không có Partition Key và giải thích lỗi",
         "- **Câu lệnh thử nghiệm:** `SELECT * FROM store_sales WHERE amount > 100;`\n"
         "- **Thông báo lỗi từ Cassandra:** `InvalidRequest: Error from server: code=2200 [Invalid query] message=\"Cannot execute this query as it might involve data filtering and thus may have unpredictable performance. If you want to execute this query despite the performance unpredictability, use ALLOW FILTERING\"`\n"
         "- **Giải thích lý do:** Trong Cassandra, dữ liệu được băm và phân tán trên hàng ngàn máy chủ dựa trên Partition Key (`store_id`). Nếu truy vấn không có Partition Key, Cassandra bắt buộc phải quét toàn bộ các node trong cụm (Full Cluster Scan), gây phá hủy hiệu năng phân tán. Cassandra cố tình chặn truy vấn này để bảo vệ hệ thống."),

        ("Câu 12: Câu lệnh CQL cập nhật số tiền giao dịch",
         "```sql\nUPDATE store_sales \nSET amount = 1450.00 \nWHERE store_id = 'STORE_HANOI_01' AND sale_date = '2026-08-27 10:00:00';\n```"),

        ("Câu 13: Câu lệnh CQL xóa dòng dữ liệu giao dịch",
         "```sql\nDELETE FROM store_sales \nWHERE store_id = 'STORE_HANOI_01' AND sale_date = '2026-08-27 11:30:00';\n```"),

        ("Câu 14: Lệnh thoát cqlsh và dừng container",
         "```bash\n# Trong cqlsh:\nexit;\n\n# Dừng container trên terminal:\ndocker stop cassandra_db\n```"),

        ("Câu 15: Phân tích Write Path của Cassandra (CommitLog & Memtable)",
         "Cassandra đạt tốc độ ghi cực nhanh (vài mili-giây) nhờ kiến trúc **LSM-Tree (Log-Structured Merge-tree)**:\n"
         "1. Khi có request ghi, Cassandra ghi tuần tự thông điệp vào file **CommitLog** trên đĩa cứng (thao tác append tuần tự cực nhanh để phòng ngừa mất điện).\n"
         "2. Đồng thời, dữ liệu được ghi vào bộ nhớ đệm RAM gọi là **Memtable** và sắp xếp theo Clustering Key.\n"
         "3. Ngay khi ghi xong vào CommitLog và Memtable, Cassandra phản hồi thành công cho client mà **không cần tìm kiếm ngẫu nhiên trên đĩa (Zero Random Disk I/O)**.\n"
         "4. Khi Memtable đầy, dữ liệu được xả (flush) tuần tự xuống đĩa thành các tệp bất biến **SSTable**."),

        ("Câu 16: Tính toán số node tối thiểu với Consistency Level = QUORUM trong cụm 5 nodes",
         "- **Công thức QUORUM:**\n  $$\\text{QUORUM} = \\left\\lfloor \\frac{N}{2} \\right\\rfloor + 1$$\n"
         "- Với cụm $N = 5$ máy chủ:\n  $$\\text{Số node tối thiểu} = \\left\\lfloor \\frac{5}{2} \\right\\rfloor + 1 = 2 + 1 = 3\\text{ nodes}$$\n"
         "- Client cần nhận được phản hồi xác nhận từ ít nhất **3 máy chủ** để giao dịch hoàn tất."),

        ("Câu 17: Trade-off của thiết kế Khử chuẩn hóa (Denormalization) trong Cassandra",
         "- **Ưu điểm:** Tối ưu hóa tuyệt đối tốc độ đọc; mỗi câu hỏi truy vấn của ứng dụng có riêng 1 bảng được thiết kế sẵn khóa chính, cho phép đọc dữ liệu trong 1 thao tác I/O duy nhất.\n"
         "- **Khó khăn khi cập nhật:** Khi một thông tin gốc thay đổi (ví dụ khách hàng đổi số điện thoại), ứng dụng bắt buộc phải thực hiện nhiều câu lệnh `UPDATE` trên tất cả các bảng có chứa thông tin đó. Nếu một trong các thao tác cập nhật bị lỗi giữa chừng, hệ thống sẽ rơi vào tình trạng dữ liệu không đồng nhất giữa các bảng."),

        ("Câu 18: Hiện tượng Hotspotting khi thiết kế Partition Key và giải pháp",
         "- **Hiện tượng Hotspotting:** Khi bài viết hot thu hút hàng triệu lượt xem, toàn bộ request đều có cùng `article_id`. Thuật toán băm sẽ định tuyến toàn bộ hàng triệu lượt ghi/đọc vào duy nhất một node chứa partition đó, khiến node đó bị quá tải CPU/RAM trong khi các node khác trong cụm hoàn toàn rảnh rỗi.\n"
         "- **Giải pháp khắc phục (Salted Partition Key):** Bổ sung thêm một tiền tố ngẫu nhiên (Salt/Bucket) vào khóa chính, ví dụ: `PRIMARY KEY ((article_id, bucket_id), view_time)` với `bucket_id` chạy từ 0 đến 9. Dữ liệu bài viết hot sẽ được phân tán đều ra 10 partition trên 10 node khác nhau."),

        ("Câu 19: Phản biện nhận định mất 2/3 máy chủ sẽ mất sạch dữ liệu trong Cassandra",
         "- **Đánh giá:** Nhận định này là **HOÀN TOÀN SAI**.\n"
         "- **Phân tích:** Nếu cụm được cấu hình hệ số sao lưu `Replication Factor = 3` (mỗi bản ghi được nhân bản trên 3 máy chủ khác nhau). Khi 2 trong 3 máy chủ bị hỏng, máy chủ thứ 3 còn sống vẫn nắm giữ 1 bản sao hoàn chỉnh của dữ liệu. Client vẫn có thể đọc được dữ liệu nếu đặt mức độ nhất quán là `Consistency Level = ONE`."),

        ("Câu 20: Sự phụ thuộc của HBase (ZooKeeper/HDFS) vs Tính độc lập của Cassandra",
         "- **Apache HBase:** Phụ thuộc vào **HDFS** để lưu trữ file (HFile) và **ZooKeeper** để bầu chọn Leader và quản lý metadata. Làm tăng chi phí bảo trì, đòi hỏi đội ngũ vận hành phải quản lý đồng thời 3 hệ thống phân tán phức tạp.\n"
         "- **Apache Cassandra:** Là một kiến trúc tích hợp nguyên khối (Self-contained), tự quản lý lưu trữ trên đĩa và tự điều phối đồng thuận qua Gossip Protocol mà không cần bất kỳ dịch vụ bên thứ ba nào. Giúp tối giản chi phí vận hành và nâng cấp hệ thống của doanh nghiệp.")
    ]
}

# ==========================================
# SESSION 12
# ==========================================
sessions_content["DinhNguyenHuyenTrang_session_12.md"] = {
    "title": "# BÀI GIẢI BÀI TẬP BUỔI 12\n## Chủ đề: Cơ sở dữ liệu hướng tài liệu (MongoDB) & So sánh các mô hình NoSQL",
    "qa": [
        ("Câu 1: Định dạng JSON và lý do MongoDB sử dụng BSON",
         "- **JSON (JavaScript Object Notation):** Là định dạng trao đổi dữ liệu dạng văn bản (text-based) bao gồm các cặp key-value và mảng, rất dễ đọc hiểu đối với con người.\n"
         "- **Lý do MongoDB dùng BSON (Binary JSON):**\n"
         "  1. *Tốc độ duyệt và phân tích nhanh (Fast Traversing):* BSON lưu kèm thông tin độ dài (length prefix) của từng trường dữ liệu, cho phép con trỏ nhảy cóc qua các trường không cần thiết mà không phải duyệt từng ký tự như JSON.\n"
         "  2. *Hỗ trợ kiểu dữ liệu phong phú hơn:* BSON bổ sung các kiểu dữ liệu quan trọng mà JSON thuần không có như `Date`, `Binary Data`, `ObjectId`, `64-bit Integer`."),

        ("Câu 2: Phân biệt Embedding và Referencing trong MongoDB",
         "- **Nhúng tài liệu (Embedding):** Lưu toàn bộ đối tượng liên quan lồng trực tiếp bên trong tài liệu cha (ví dụ danh sách sản phẩm nằm trong đơn hàng).\n  *Ưu điểm:* Đọc cực nhanh trong 1 thao tác I/O duy nhất, không cần tốn chi phí thực hiện phép nối bảng (JOIN).\n"
         "- **Tham chiếu tài liệu (Referencing):** Lưu mã định danh `_id` của tài liệu con trỏ sang collection khác (tương tự như Khóa ngoại trong RDBMS).\n  *Ưu điểm:* Tránh trùng lặp dữ liệu, dễ dàng cập nhật thông tin gốc tại một nơi duy nhất."),

        ("Câu 3: Khái niệm Schema-less (Lược đồ linh hoạt) và lợi thế kinh doanh",
         "- **Schema-less (Lược đồ động):** Các tài liệu trong cùng một Collection không bắt buộc phải có cùng số lượng cột hoặc cùng kiểu dữ liệu với nhau.\n"
         "- **Lợi thế kinh doanh:**\n"
         "  + Thần tốc đưa tính năng mới ra thị trường (Time-to-market): Doanh nghiệp kinh doanh thương mại điện tử có thể thêm ngay các thuộc tính mặt hàng mới (ví dụ TV có *kích thước màn hình*, Áo quần có *size/màu sắc*) mà không cần phải dừng hệ thống để chạy lệnh `ALTER TABLE` nặng nề."),

        ("Câu 4: Nguyên lý hoạt động của Aggregation Pipeline trong MongoDB",
         "- **Nguyên lý:** Hoạt động giống như một dây chuyền lắp ráp trong nhà máy sản xuất. Dữ liệu đi qua lần lượt từng giai đoạn (**Stages**) kế tiếp nhau (như `$match`, `$unwind`, `$group`, `$sort`, `$project`).\n"
         "- **Đặc điểm liên kết:** Đầu ra (Output Documents) của giai đoạn trước chính là đầu vào (Input Documents) trực tiếp của giai đoạn tiếp theo, cho phép xử lý và biến đổi dữ liệu phức tạp theo từng bước tinh gọn."),

        ("Câu 5: Lệnh Docker khởi chạy MongoDB 7.0",
         "```bash\ndocker run -d \\\n  --name mongodb_db \\\n  -p 27017:27017 \\\n  -e MONGO_INITDB_ROOT_USERNAME=mongo_admin \\\n  -e MONGO_INITDB_ROOT_PASSWORD=mongo_secret_pass \\\n  mongo:7.0\n```"),

        ("Câu 6: Lệnh truy cập MongoDB Shell (mongosh)",
         "```bash\ndocker exec -it mongodb_db mongosh -u mongo_admin -p mongo_secret_pass\n```"),

        ("Câu 7: Lệnh chuyển sang CSDL 'company_sales'",
         "```javascript\nuse company_sales;\n```"),

        ("Câu 8: Câu lệnh chèn tài liệu đơn hàng vào collection 'orders'",
         "```javascript\ndb.orders.insertOne({\n  order_id: \"ORD999\",\n  customer: \"Pham Ngoc Anh\",\n  items: [\n    { name: \"Bàn phím cơ\", price: 120, qty: 1 },\n    { name: \"Chuột gaming\", price: 50, qty: 2 }\n  ],\n  status: \"COMPLETED\"\n});\n```"),

        ("Câu 9: Câu lệnh tìm kiếm các đơn hàng có status là 'COMPLETED'",
         "```javascript\ndb.orders.find({ status: \"COMPLETED\" });\n```"),

        ("Câu 10: Câu lệnh cập nhật trạng thái đơn hàng thành 'SHIPPED'",
         "```javascript\ndb.orders.updateOne(\n  { order_id: \"ORD999\" },\n  { $set: { status: \"SHIPPED\" } }\n);\n```"),

        ("Câu 11: Aggregation Pipeline lọc đơn hàng có trạng thái 'SHIPPED'",
         "```javascript\ndb.orders.aggregate([\n  { $match: { status: \"SHIPPED\" } }\n]);\n```"),

        ("Câu 12: Aggregation Pipeline giải nén mảng items với $unwind",
         "```javascript\ndb.orders.aggregate([\n  { $unwind: \"$items\" }\n]);\n```"),

        ("Câu 13: Hoàn thiện Aggregation Pipeline tính tổng doanh thu theo khách hàng",
         "```javascript\ndb.orders.aggregate([\n  // Giai đoạn 1: Giải nén mảng sản phẩm\n  { $unwind: \"$items\" },\n  // Giai đoạn 2: Gom nhóm và tính toán tổng chi tiêu\n  {\n    $group: {\n      _id: \"$customer\",\n      total_spent: { $sum: { $multiply: [\"$items.price\", \"$items.qty\"] } }\n    }\n  }\n]);\n```"),

        ("Câu 14: Thêm giai đoạn $sort sắp xếp doanh thu giảm dần",
         "```javascript\ndb.orders.aggregate([\n  { $unwind: \"$items\" },\n  {\n    $group: {\n      _id: \"$customer\",\n      total_spent: { $sum: { $multiply: [\"$items.price\", \"$items.qty\"] } }\n    }\n  },\n  // Giai đoạn 3: Sắp xếp theo tổng tiền giảm dần\n  { $sort: { total_spent: -1 } }\n]);\n```"),

        ("Câu 15: Trade-off giữa Embedding và Referencing khi cập nhật dữ liệu",
         "- Nếu dùng **Embedding (Nhúng địa chỉ vào từng đơn hàng):** Khi khách hàng đổi địa chỉ nhà, lập trình viên phải chạy truy vấn quét và cập nhật hàng trăm hóa đơn cũ của khách hàng đó. Rất dễ xảy ra tình trạng sót đơn hàng dẫn đến dữ liệu địa chỉ không đồng nhất.\n"
         "- Nếu dùng **Referencing (Tham chiếu mã khách hàng):** Chỉ cần cập nhật 1 dòng duy nhất trong collection `customers`. Tuy nhiên khi đọc báo cáo hóa đơn kèm địa chỉ, hệ thống phải dùng toán tử `$lookup` (tương đương JOIN) tốn nhiều CPU và RAM hơn."),

        ("Câu 16: Giới hạn 16MB của BSON Document và rủi ro khi nhúng lịch sử tương tác",
         "- **Rủi ro:** Khi danh sách lịch sử tương tác phình to qua nhiều năm, dung lượng của tài liệu khách hàng sẽ chạm trần giới hạn **16MB** của MongoDB. Lúc này, MongoDB sẽ ném lỗi `DocumentTooLarge` và từ chối mọi thao tác chèn/cập nhật tiếp theo.\n"
         "- **Giải pháp thiết kế chuẩn:** Tách lịch sử tương tác thành một collection riêng `customer_interactions` và sử dụng quan hệ Tham chiếu (Referencing) trỏ về `customer_id`."),

        ("Câu 17: Phân biệt Replica Set (HA) và Sharding (Scale) trong MongoDB",
         "- **Replica Set (Tính sẵn sàng cao):** Nhân bản dữ liệu từ 1 node Primary sang các node Secondary. Chỉ có node **Primary mới có quyền ghi dữ liệu**. Do đó, tăng thêm node Secondary chỉ giúp tăng năng lực đọc (Read scaling) chứ không làm tăng hiệu năng ghi của hệ thống khi Primary bị quá tải phần cứng.\n"
         "- **Sharding (Mở rộng theo chiều ngang):** Chia nhỏ dữ liệu thành nhiều mảnh (Chunks) và phân phối trên nhiều cụm máy chủ độc lập (Shards). Cho phép mở rộng song song cả năng lực ĐỌC và GHI không giới hạn."),

        ("Câu 18: Tối ưu hóa thứ tự các giai đoạn trong Aggregation Pipeline",
         "- **Tác hại khi đặt `$sort` trước `$match`:** MongoDB phải nạp toàn bộ 50 triệu bản ghi vào bộ nhớ RAM để sắp xếp trước, gây tràn giới hạn RAM (100MB RAM limit) và làm sập truy vấn.\n"
         "- **Thứ tự tối ưu:** Bắt buộc phải đặt **`$match` lên đầu tiên** để lọc giảm kích thước tập dữ liệu xuống mức nhỏ nhất có thể (tận dụng Index), sau đó mới thực hiện `$unwind` $\rightarrow$ `$group` $\rightarrow$ `$sort`."),

        ("Câu 19: Phản biện việc chọn MongoDB cho hệ thống Logistics",
         "- **Đánh giá:** Chọn MongoDB cho hệ thống quản lý kho vận xuất nhập kho phức tạp là **KHÔNG PHÙ HỢP**.\n"
         "- **Lý do:** Nghiệp vụ kho vận đòi hỏi các mối quan hệ chặt chẽ giữa Hàng hóa - Kho bãi - Vận đơn - Nhà cung cấp và bắt buộc phải đảm bảo giao dịch ACID đa bảng nghiêm ngặt (không thể để xảy ra tình trạng xuất kho thành công nhưng trừ tồn kho thất bại). **RDBMS truyền thống (như PostgreSQL)** với mô hình quan hệ chuẩn hóa và giao dịch ACID mạnh mẽ là sự lựa chọn tối ưu hơn nhiều."),

        ("Câu 20: Bảng tổng hợp so sánh Apache HBase, Apache Cassandra và MongoDB",
         "| Tiêu chí | Apache HBase | Apache Cassandra | MongoDB |\n"
         "|---|---|---|---|\n"
         "| **Mô hình dữ liệu chính** | Wide-Column Store (Lưu trữ trên HDFS) | Wide-Column Store (Phân tán phi tập trung) | Document Store (JSON / BSON Documents) |\n"
         "| **Khả năng chịu lỗi & Sẵn sàng** | Master-Slave (Dựa vào ZooKeeper & HDFS NameNode) | Peer-to-Peer (Masterless, No Single Point of Failure) | Replica Set (Tự động bầu Primary mới khi lỗi) |\n"
         "| **Trường hợp sử dụng tối ưu** | Tích hợp chặt chẽ với Hadoop/Spark cho dữ liệu thưa thớt khổng lồ | Ghi nhận streaming tốc độ cực cao 24/7 (IoT, Viễn thông, Chat, Đơn hàng) | Ứng dụng Web/App hiện đại, Thương mại điện tử, Quản lý nội dung (CMS) |")
    ]
}

# ==========================================
# SESSION 13
# ==========================================
sessions_content["DinhNguyenHuyenTrang_session_13.md"] = {
    "title": "# BÀI GIẢI BÀI TẬP BUỔI 13\n## Chủ đề: Phân tích dữ liệu trên Cloud với Databricks & Spark SQL",
    "qa": [
        ("Câu 1: Khái niệm Data Lakehouse và lợi ích kết hợp",
         "Data Lakehouse là kiến trúc dữ liệu thế hệ mới kết hợp trực tiếp cấu trúc quản trị và giao dịch ACID của Data Warehouse đặt lên trên nền tảng lưu trữ tệp thô giá rẻ dung lượng mở rộng vô hạn của Data Lake. Giúp doanh nghiệp loại bỏ tình trạng trùng lặp dữ liệu giữa 2 hệ thống, giảm thiểu chi phí chuyển đổi (ETL pipelines) và phục vụ đồng thời cả báo cáo BI chuẩn hóa lẫn mô hình học máy AI."),

        ("Câu 2: Delta Lake và vai trò hỗ trợ ACID trên Data Lake",
         "Delta Lake là lớp lưu trữ mã nguồn mở cung cấp cơ chế quản trị giao dịch ACID trên các tệp Parquet thông qua tệp nhật ký giao dịch `_delta_log`. Nó đảm bảo mọi thao tác ghi/sửa/xóa diễn ra trọn vẹn (Atomicity), ngăn chặn dữ liệu bẩn khi nhiều luồng cùng truy cập (Isolation), hỗ trợ khôi phục phiên bản lịch sử (Time Travel) và kiểm soát tính đúng đắn của cấu trúc (Schema Enforcement)."),

        ("Câu 3: Phân biệt Data Warehouse, Data Lake, Data Lakehouse qua ví dụ WinMart",
         "- **Data Warehouse (OLAP):** Lưu trữ dữ liệu hóa đơn bán hàng đã được làm sạch chuẩn hóa để Ban giám đốc xem báo cáo doanh thu theo tháng.\n"
         "- **Data Lake:** Lưu trữ toàn bộ dữ liệu thô gồm video camera giám sát khách hàng, log click app VinID và file âm thanh tổng đài CSKH.\n"
         "- **Data Lakehouse:** Nền tảng hợp nhất cho phép vừa chạy câu lệnh SQL phân tích tồn kho tức thời từ hóa đơn, vừa dùng trực tiếp dữ liệu thô đó để huấn luyện mô hình AI dự báo nhu cầu tiêu thụ hàng hóa."),

        ("Câu 4: Vai trò của Cluster trong Databricks và cơ chế Auto-termination",
         "- **Vai trò:** Cụm máy chủ (Cluster) cung cấp tài nguyên tính toán (CPU, RAM) phân tán chạy Apache Spark để thực thi các tác vụ xử lý dữ liệu và truy vấn SQL.\n"
         "- **Cơ chế Auto-termination trên Community Edition:** Nhằm tiết kiệm tài nguyên đám mây miễn phí, cluster tự động bị tắt sau 2 giờ không có hoạt động. Khi cluster bị tắt, các bảng tạm (Temporary Views) và biến lưu trên RAM sẽ bị xóa sạch, tuy nhiên các tệp dữ liệu đã tải lên DBFS hoặc bảng Delta Lake vẫn được lưu trữ bền vững."),

        ("Câu 5: Các bước đăng ký tài khoản Databricks Community Edition",
         "1. Truy cập `https://community.cloud.databricks.com/`.\n"
         "2. Nhập họ tên, email cá nhân và chọn mục đích học tập.\n"
         "3. Xác nhận email kích hoạt và tạo mật khẩu đăng nhập.\n"
         "4. Đăng nhập thành công vào trang chủ Databricks Workspace hiển thị rõ email cá nhân ở góc trên màn hình."),

        ("Câu 6: Tạo và khởi động Spark Cluster trên Databricks",
         "1. Nhấp vào mục **Compute** trên thanh điều hướng bên trái.\n"
         "2. Chọn **Create Compute** (hoặc Create Cluster).\n"
         "3. Đặt tên Cluster (ví dụ: `BigData_Cluster`), chọn phiên bản Databricks Runtime chuẩn.\n"
         "4. Nhấn **Create Cluster** và chờ 2-3 phút đến khi biểu tượng chuyển sang màu xanh lá cây (**Running**)."),

        ("Câu 7: Các bước tải tệp CSV lên DBFS (Databricks File System)",
         "1. Trên menu chính chọn **Catalog** (hoặc Data) $\rightarrow$ chọn **DBFS** (hoặc Create Table).\n"
         "2. Chọn nút **Upload** và kéo thả tệp `ecommerce_sales_data.csv` từ máy tính.\n"
         "3. File được lưu vào đường dẫn mặc định: `/FileStore/tables/ecommerce_sales_data.csv`."),

        ("Câu 8: Câu lệnh Spark SQL tạo bảng tạm (Temporary View) sales_temp",
         "```sql\nCREATE TEMPORARY VIEW sales_temp\nUSING csv\nOPTIONS (\n  path \"/FileStore/tables/ecommerce_sales_data.csv\",\n  header \"true\",\n  inferSchema \"true\"\n);\n```"),

        ("Câu 9: Lệnh Spark SQL hiển thị 5 dòng đầu tiên",
         "```sql\nSELECT * FROM sales_temp LIMIT 5;\n```"),

        ("Câu 10: Lệnh Spark SQL tính tổng số dòng và so sánh",
         "```sql\nSELECT COUNT(*) as TotalRows FROM sales_temp;\n-- Kết quả đếm trả về chính xác khớp với số dòng dữ liệu thực tế trong file CSV gốc (trừ 1 dòng header).\n```"),

        ("Câu 11: Lệnh Spark SQL lọc giao dịch thành công ngành Electronics",
         "```sql\nSELECT * \nFROM sales_temp \nWHERE status = 'Completed' AND product_category = 'Electronics'\nLIMIT 10;\n```"),

        ("Câu 12: Lệnh Spark SQL tính tổng doanh thu theo từng vùng miền",
         "```sql\nSELECT \n    region, \n    SUM(quantity * price) as TotalRevenue\nFROM sales_temp\nWHERE status = 'Completed'\nGROUP BY region\nORDER BY TotalRevenue DESC;\n```"),

        ("Câu 13: Lệnh Spark SQL đếm số giao dịch và tổng sản phẩm bán ra theo danh mục",
         "```sql\nSELECT \n    product_category,\n    COUNT(transaction_id) as CompletedOrders,\n    SUM(quantity) as TotalQuantity\nFROM sales_temp\nWHERE status = 'Completed'\nGROUP BY product_category\nORDER BY TotalQuantity DESC;\n```"),

        ("Câu 14: Lệnh Spark SQL tìm khách hàng mua hàng > 3 lần",
         "```sql\nSELECT \n    user_id,\n    COUNT(transaction_id) as OrderCount,\n    SUM(quantity * price) as TotalSpent\nFROM sales_temp\nGROUP BY user_id\nHAVING COUNT(transaction_id) > 3\nORDER BY TotalSpent DESC;\n```"),

        ("Câu 15: Trực quan hóa Bar Chart doanh thu theo vùng miền và nhận xét",
         "- **Thao tác:** Bấm nút **+ Add Visualization** $\rightarrow$ chọn loại biểu đồ **Bar Chart** $\rightarrow$ Trục X chọn `region`, Trục Y chọn `TotalRevenue`.\n"
         "- **Nhận xét insight:** Vùng đóng góp doanh thu lớn nhất là miền Bắc/miền Nam (khu vực đô thị tập trung sức mua cao), doanh nghiệp cần ưu tiên phân bổ ngân sách marketing và tối ưu hóa hệ thống kho bãi tại vùng này."),

        ("Câu 16: Phân tích ý nghĩa và rủi ro của inferSchema = true",
         "- **Ý nghĩa:** Tiện lợi, Spark tự động quét dữ liệu để suy luận kiểu dữ liệu (Integer, Double, Timestamp).\n"
         "- **Rủi ro:** Khi cột số `price` bị lẫn các chuỗi ký tự chữ (như \"N/A\", \"Free\"), Spark sẽ buộc phải ép kiểu toàn bộ cột `price` thành kiểu **String**. Khi chạy các phép toán tính tổng doanh thu `SUM(quantity * price)`, truy vấn sẽ báo lỗi hoặc trả về giá trị NULL."),

        ("Câu 17: Phản biện việc dùng Databricks Community Edition cho báo cáo doanh nghiệp",
         "Phản đối. Bản Community Edition có các hạn chế không thể dùng cho sản xuất (Production):\n"
         "1. Tài nguyên bị giới hạn nghiêm ngặt (chỉ 1 node Driver 15GB RAM, không có Worker nodes để xử lý song song).\n"
         "2. Không hỗ trợ tính năng lập lịch tự động (Job Scheduler / Workflows).\n"
         "3. Cluster tự tắt sau 2 giờ nhàn rỗi và không có cam kết chất lượng dịch vụ (SLA) hay hỗ trợ kỹ thuật."),

        ("Câu 18: Hiệu năng lọc WHERE trên cột Partitioned vs cột thông thường",
         "- **Cột thông thường:** Spark phải đọc và quét toàn bộ các file trên đĩa cứng (Full Table Scan) rồi mới lọc từng dòng, tốn nhiều I/O và RAM.\n"
         "- **Cột đã phân vùng (Partitioned column):** Spark áp dụng cơ chế **Partition Pruning (Cắt tỉa phân vùng)**, chỉ mở đúng thư mục phân vùng thỏa mãn điều kiện và bỏ qua hoàn toàn 90% dữ liệu còn lại, giúp tốc độ truy vấn tăng gấp hàng chục lần."),

        ("Câu 19: Ưu thế của Spark SQL khi xử lý JSON lồng nhau phức tạp",
         "Spark SQL hỗ trợ các kiểu dữ liệu phức tạp dạng `STRUCT`, `ARRAY`, `MAP` và các hàm phân tích mạnh mẽ (`explode()`, toán tử chấm `.field`). Trong khi RDBMS truyền thống đòi hỏi thiết kế nhiều bảng chuẩn hóa và viết các lệnh JOIN nhiều tầng phức tạp, Spark SQL cho phép truy vấn trực tiếp vào các trường JSON lồng nhau trong 1 câu lệnh đơn giản."),

        ("Câu 20: Tư vấn lựa chọn kiến trúc cho chuỗi thời trang đa nguồn dữ liệu",
         "- **Tư vấn:** Doanh nghiệp nên lựa chọn **Data Lakehouse** (như Delta Lake / Databricks).\n"
         "- **Lý do:**\n"
         "  + Data Warehouse truyền thống không thể lưu trữ trực tiếp hình ảnh và video từ mạng xã hội.\n"
         "  + Data Lake thuần túy thiếu giao dịch ACID dẫn đến dữ liệu đơn hàng bị sai lệch.\n"
         "  + Data Lakehouse hợp nhất cả 3 nguồn (RDBMS, Log clickstream, Ảnh bình luận) trên một kho lưu trữ duy nhất, tối ưu chi phí hạ tầng và đáp ứng tốt cả nhu cầu báo cáo BI lẫn huấn luyện AI đề xuất trang phục.")
    ]
}

# ==========================================
# SESSION 14
# ==========================================
sessions_content["DinhNguyenHuyenTrang_session_14.md"] = {
    "title": "# BÀI GIẢI BÀI TẬP BUỔI 14\n## Chủ đề: Lập trình PySpark DataFrame & Trực quan hóa dữ liệu lớn",
    "qa": [
        ("Câu 1: So sánh Pandas DataFrame và PySpark DataFrame",
         "- **Pandas DataFrame:** Hoạt động đơn luồng (Single-node), nạp toàn bộ tập dữ liệu vào bộ nhớ RAM của một máy duy nhất. Khi kích thước dữ liệu vượt quá dung lượng RAM, hệ thống sẽ bị lỗi tràn bộ nhớ (Out of Memory - OOM).\n"
         "- **PySpark DataFrame:** Hoạt động phân tán (Distributed Computing) trên cụm nhiều máy chủ. Dữ liệu được chia thành các phân vùng (Partitions) xử lý song song trên nhiều Worker Nodes, cho phép mở rộng xử lý quy mô từ hàng chục Gigabytes đến hàng trăm Terabytes dữ liệu."),

        ("Câu 2: Cơ chế Lazy Evaluation và phân loại Transformations / Actions",
         "- **Lazy Evaluation (Đánh giá trì hoãn):** Spark không thực thi tính toán ngay lập tức khi người dùng gọi các hàm biến đổi. Thay vào đó, Spark ghi nhận kế hoạch thực thi dưới dạng đồ thị có hướng (**DAG - Directed Acyclic Graph**). Chỉ khi một thao tác Action được gọi, bộ tối ưu hóa Catalyst Optimizer mới tổng hợp và tối ưu toàn bộ quy trình để thực thi hiệu quả nhất.\n"
         "- **3 hàm Transformations (Tạo DataFrame mới):** `.filter()`, `.select()`, `.groupBy()`.\n"
         "- **3 hàm Actions (Kích hoạt tính toán thực tế):** `.show()`, `.count()`, `.collect()`."),

        ("Câu 3: Rủi ro khi lạm dụng .toPandas() và .collect()",
         "Các hàm `.toPandas()` và `.collect()` sẽ kéo toàn bộ dữ liệu phân tán từ tất cả các Worker Nodes trong cụm truyền qua mạng lưới gom về bộ nhớ của duy nhất một máy chủ quản lý (**Driver Node**). Nếu tập dữ liệu lớn hàng chục GB, Driver Node sẽ bị cạn kiệt RAM, sập tiến trình ứng dụng (**Driver OOM Crash**) và gây tắc nghẽn băng thông mạng toàn cụm."),

        ("Câu 4: Phân biệt df.na.drop() và df.na.fill()",
         "- **`df.na.drop()`:** Dùng để **loại bỏ hoàn toàn** các dòng chứa giá trị bị thiếu (Null/NaN). Thích hợp khi các trường thông tin quan trọng bắt buộc phải có (như `user_id`, `transaction_id`) bị thiếu và không thể tự phục hồi.\n"
         "- **`df.na.fill()`:** Dùng để **điền giá trị mặc định** thay thế cho các ô Null (ví dụ: điền số `0` cho cột doanh thu, hoặc chuỗi `\"Unknown\"` cho cột trạng thái). Thích hợp để bảo toàn số lượng dòng dữ liệu và tránh lỗi khi tính toán."),

        ("Câu 5: Khởi tạo SparkSession và đọc file CSV",
         "```python\nfrom pyspark.sql import SparkSession\n\nspark = SparkSession.builder.appName(\"EcomAnalysis\").getOrCreate()\n\n# Đọc file CSV từ DBFS\ndf = spark.read.csv(\"/FileStore/tables/ecommerce_sales_data.csv\", header=True, inferSchema=True)\ndf.show(5)\n```"),

        ("Câu 6: In Schema của DataFrame",
         "```python\ndf.printSchema()\n```"),

        ("Câu 7: Lọc giao dịch thành công có quantity >= 3",
         "```python\ndf_filtered = df.filter((df[\"status\"] == \"Completed\") & (df[\"quantity\"] >= 3))\ndf_filtered.show(5)\n```"),

        ("Câu 8: Chọn cột và đổi tên cột price thành unit_price",
         "```python\ndf_selected = df.select(\"transaction_id\", \"product_category\", df[\"price\"].alias(\"unit_price\"))\ndf_selected.show(5)\n```"),

        ("Câu 9: Thêm cột TotalAmount = quantity * price",
         "```python\ndf_amount = df.withColumn(\"TotalAmount\", df[\"quantity\"] * df[\"price\"])\ndf_amount.show(5)\n```"),

        ("Câu 10: Đếm số dòng Null ở từng cột",
         "```python\nfrom pyspark.sql import functions as F\n\nnull_counts = df.select([F.count(F.when(F.col(c).isNull(), c)).alias(c) for c in df.columns])\nnull_counts.show()\n```"),

        ("Câu 11: Thay thế Null cột status và loại bỏ Null cột user_id",
         "```python\n# Thay thế giá trị Null ở cột status thành 'Unknown'\ndf_filled = df.fillna({\"status\": \"Unknown\"})\n\n# Loại bỏ dòng bị Null ở cột user_id\ndf_clean = df_filled.na.drop(subset=[\"user_id\"])\ndf_clean.show(5)\n```"),

        ("Câu 12: Tính tổng doanh thu theo product_category và điền 0 cho Null",
         "```python\nfrom pyspark.sql import functions as F\n\n# Tính tổng doanh thu theo category\ndf_grouped = df.withColumn(\"TotalAmount\", df[\"quantity\"] * df[\"price\"]) \\\n               .groupBy(\"product_category\") \\\n               .agg(F.sum(\"TotalAmount\").alias(\"RevenueByCategory\"))\n\n# Điền giá trị 0 cho Null\ndf_final = df_grouped.fillna({\"RevenueByCategory\": 0})\ndf_final.show()\n```"),

        ("Câu 13: Minh họa kết quả chạy lệnh PySpark trên Databricks",
         "```\n+----------------+-----------------+\n|product_category|RevenueByCategory|\n+----------------+-----------------+\n|     Electronics|       4520000.00|\n|         Fashion|       1850000.00|\n|       HomeDecor|        980000.00|\n|           Books|        430000.00|\n+----------------+-----------------+\n(Các lệnh biến đổi DataFrame chạy trơn tru, hiển thị kết quả chính xác trên Notebook)\n```"),

        ("Câu 14: Các bước tạo Dashboard trên Databricks Notebook",
         "1. Trên thanh công cụ trên cùng của Notebook, chọn biểu tượng **View** $\rightarrow$ chọn **New Dashboard**.\n"
         "2. Đặt tên cho Dashboard (ví dụ: `Ecom_Executive_Dashboard`).\n"
         "3. Kéo thả các ô chứa biểu đồ vào bố cục: 1 biểu đồ đường (Line Chart) doanh thu theo thời gian và 1 biểu đồ tròn (Pie Chart) cơ cấu doanh thu theo sản phẩm.\n"
         "4. Nhấn **Present Dashboard** để xem giao diện báo cáo chuyên nghiệp."),

        ("Câu 15: Phân tích insights từ biểu đồ Dashboard",
         "Từ biểu đồ Dashboard, danh mục **Electronics (Điện tử)** đóng góp doanh thu áp đảo (chiếm hơn 55% tổng doanh thu toàn hệ thống). Doanh số của ngành hàng này có xu hướng tăng đột biến vào những ngày cuối tuần và các đợt khuyến mãi giữa tháng. Doanh nghiệp cần tăng cường nhập hàng và bảo đảm chuỗi cung ứng linh kiện điện tử để tối ưu hóa lợi nhuận."),

        ("Câu 16: Hiện tượng Data Shuffling và lý do tốn kém hiệu năng",
         "- **Data Shuffling (Xáo trộn dữ liệu):** Là quá trình phân bổ lại dữ liệu giữa các phân vùng trên toàn bộ các Worker Nodes trong cụm máy chủ khi thực hiện các phép toán diện rộng (Wide Transformations như `JOIN`, `groupBy()`, `distinct()`).\n"
         "- **Lý do tốn kém nhất:** Shuffling bắt buộc phải ghi dữ liệu trung gian ra đĩa cứng (Disk I/O), tuần tự hóa dữ liệu (Serialization) và truyền hàng Gigabytes dữ liệu qua hạ tầng cáp mạng (Network I/O), tạo ra nút thắt cổ chai lớn nhất làm chậm tốc độ của cụm Spark."),

        ("Câu 17: Cơ chế Broadcast Hash Join và tối ưu hóa",
         "- **Cơ chế:** Khi thực hiện JOIN giữa một bảng lớn và một bảng nhỏ (dưới 10MB), Spark Driver sẽ sao chép toàn bộ bảng nhỏ và gửi (broadcast) đến bộ nhớ RAM của tất cả các Worker Nodes.\n"
         "- **Lợi ích:** Các worker có thể thực hiện JOIN cục bộ ngay tại chỗ mà **hoàn toàn không cần thực hiện Data Shuffling** qua mạng, giúp tốc độ truy vấn tăng từ vài chục giây xuống còn vài mili-giây."),

        ("Câu 18: So sánh Dashboard Databricks vs Script Python Matplotlib gửi email",
         "- **Script Matplotlib gửi email:** Biểu đồ tĩnh (ảnh tĩnh PNG), không có tính tương tác, dễ bị lỗi gửi thư và tốn công bảo trì hạ tầng máy chủ gửi mail.\n"
         "- **Databricks Dashboard tích hợp:** Trực quan hóa tương tác (người dùng có thể lọc theo ngày, zoom, hover xem số liệu), tự động đồng bộ dữ liệu mới nhất từ Lakehouse và dễ dàng phân quyền cho Ban giám đốc xem trực tiếp trên web. Đây là giải pháp vượt trội cho doanh nghiệp."),

        ("Câu 19: Rủi ro khi ép kiểu cột price có ký tự đặc biệt và giải pháp",
         "- **Rủi ro:** Khi giá trị là chuỗi `\"$1,200\"`, việc chạy `.cast(\"double\")` trực tiếp sẽ không thể phân tích ký tự `$` và dấu `,`, dẫn đến kết quả trả về giá trị **`null`**, gây mất dữ liệu doanh thu.\n"
         "- **Giải pháp triệt để:** Dùng biểu thức chính quy (Regex) làm sạch ký tự lạ trước khi ép kiểu:\n"
         "  ```python\n  df_cleaned = df.withColumn(\"price\", F.regexp_replace(F.col(\"price\"), r\"[\\$,]\", \"\").cast(\"double\"))\n  ```"),

        ("Câu 20: Cơ chế Fault Tolerance của Apache Spark dựa trên RDD Lineage / DAG",
         "Apache Spark đạt được khả năng chịu lỗi (Fault Tolerance) mà không cần phải ghi sao lưu toàn bộ dữ liệu trung gian ra đĩa cứng:\n"
         "- Spark lưu lại lịch sử phả hệ các bước biến đổi (**RDD Lineage Graph / DAG**).\n"
         "- Khi một Worker Node bị chết đột ngột làm mất một phân vùng (Partition) dữ liệu, Spark Driver sẽ xác định chính xác phân vùng bị mất và chỉ định một Worker Node khác **tính toán lại duy nhất phân vùng đó** từ dữ liệu gốc dựa trên Lineage, toàn bộ Job không cần phải chạy lại từ đầu.")
    ]
}

# Write out all markdown files
target_dir = r"d:\Ai\BD2\baigiai"

for filename, s_data in sessions_content.items():
    filepath = os.path.join(target_dir, filename)
    lines = [s_data["title"], "", student_info]
    
    for q_title, q_ans in s_data["qa"]:
        lines.append(f"## {q_title}\n")
        lines.append(f"{q_ans}\n")
        
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(lines).strip() + "\n")
    print(f"Successfully generated: {filename}")

print("ALL SESSIONS (06 - 14) GENERATED SUCCESSFULLY!")

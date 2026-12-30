# BÁO CÁO BÀI TẬP BUỔI 03
**Môn học:** Big Data
**Họ và tên sinh viên:** Đinh Nguyễn Huyền Trang
**Mã số sinh viên (MSSV):** 2403700115
**Lớp/Nhóm:** Đại học Quản lý và Công nghệ TPHCM

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Phân biệt sự khác nhau cốt lõi giữa Xử lý theo lô (Batch Processing) và Xử lý luồng (Stream Processing) về độ trễ, kích thước dữ liệu và trường hợp sử dụng.
- **Trả lời:**
  - **Batch Processing (Xử lý theo lô):** Gom toàn bộ dữ liệu lớn trong một khoảng thời gian (giờ/ngày) lại và xử lý cùng một lúc. Độ trễ cao (tính bằng phút, giờ). Kích thước dữ liệu xác định (Bounded Data). *Trường hợp sử dụng:* Báo cáo tài chính cuối tháng, sao lưu dữ liệu lịch sử, huấn luyện mô hình học máy định kỳ.
  - **Stream Processing (Xử lý dòng):** Xử lý từng sự kiện hoặc các micro-batch nhỏ liên tục ngay khi dữ liệu vừa phát sinh. Độ trễ cực thấp (tính bằng mili-giây hoặc giây). Kích thước dữ liệu vô hạn (Unbounded Data). *Trường hợp sử dụng:* Phát hiện gian lận thẻ tín dụng, giám sát an ninh mạng, định giá động xe công nghệ (Grab).

**Câu 2:** *(R/U)* Trong bài toán Phát hiện gian lận thẻ tín dụng ngân hàng, tại sao bắt buộc phải sử dụng Stream Processing thay vì Batch Processing?
- **Trả lời:**
  - Kẻ gian thực hiện rút tiền hoặc thanh toán bất hợp pháp chỉ mất vài giây. Nếu sử dụng Batch Processing chạy theo chu kỳ mỗi giờ hoặc cuối ngày, khi hệ thống phát hiện ra giao dịch bất thường thì tiền đã bị rút khỏi tài khoản và tổn thất tài chính đã xảy ra. Stream Processing cho phép phân tích hành vi và chấm điểm rủi ro (Fraud Score) ngay trong mili-giây giao dịch đang diễn ra để tự động từ chối thanh toán và khóa thẻ tức thì.

**Câu 3:** *(R/U)* Trình bày vai trò của 3 thành phần cốt lõi cấu thành nên hệ sinh thái Apache Hadoop: HDFS, YARN, và MapReduce.
- **Trả lời:**
  - **HDFS (Hadoop Distributed File System):** Hệ thống tệp phân tán chịu trách nhiệm lưu trữ các tệp dữ liệu khổng lồ trên nhiều máy chủ vật lý với cơ chế tự động nhân bản (Replication) để chống mất mát dữ liệu.
  - **YARN (Yet Another Resource Negotiator):** Tầng quản lý và điều phối tài nguyên phần cứng (CPU, RAM) tập trung cho toàn bộ cụm máy chủ, phân bổ tài nguyên cho các ứng dụng chạy đồng thời.
  - **MapReduce:** Khung lập trình và mô hình tính toán phân tán (chia nhỏ bài toán thành các tác vụ Map song song và tổng hợp kết quả qua tác vụ Reduce).

**Câu 4:** *(R/U)* Tại sao Apache Spark lại đạt được tốc độ tính toán nhanh hơn gấp 10 đến 100 lần so với Hadoop MapReduce truyền thống?
- **Trả lời:**
  - Điểm khác biệt cốt lõi là **Điện toán trong bộ nhớ (In-Memory Computing)**. MapReduce bắt buộc phải ghi dữ liệu trung gian của từng giai đoạn xuống đĩa cứng HDFS (Disk I/O), gây nghẽn tốc độ. Trong khi đó, Apache Spark lưu giữ toàn bộ dữ liệu trung gian trực tiếp trên bộ nhớ RAM của các Worker Nodes và chỉ ghi xuống đĩa khi thật sự cần thiết, giúp loại bỏ hoàn toàn chi phí đọc/ghi ổ cứng lặp lại.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết lệnh terminal để tạo cấu trúc thư mục làm việc gồm thư mục dữ liệu thô `data/raw` và thư mục kết quả `output/processed`.
- **Lệnh Terminal:**
```bash
mkdir -p data/raw output/processed
```

**Câu 6:** *(Ap)* Viết lệnh Docker Compose để khởi chạy cụm Apache Spark (gồm 1 Spark Master và 1 Spark Worker) chạy nền.
- **Lệnh Docker:**
```bash
docker compose up -d
```

**Câu 7:** *(Ap)* Viết lệnh kiểm tra trạng thái hoạt động của các container trong cụm Spark vừa khởi tạo.
- **Lệnh Docker:**
```bash
docker ps
```

**Câu 8:** *(Ap)* Truy cập giao diện Web UI của Spark Master trên trình duyệt và chỉ ra cổng truy cập mặc định cùng thông số quan trọng cần quan sát.
- **Trả lời:**
  - Địa chỉ truy cập: `http://localhost:8080`
  - Thông số quan trọng: **Alive Workers** (phải hiển thị ít nhất `1` Worker đang hoạt động) và **Cores/Memory** (tổng số nhân CPU và dung lượng RAM mà cụm đang sẵn sàng cấp phát).

**Câu 9:** *(Ap)* Viết lệnh truy cập vào giao diện dòng lệnh (bash shell) bên trong container `spark-master`.
- **Lệnh Docker:**
```bash
docker exec -it spark-master /bin/bash
```

**Câu 10:** *(Ap)* Viết lệnh kiểm tra nhật ký hoạt động (Logs) của container `spark-master` để chẩn đoán lỗi.
- **Lệnh Docker:**
```bash
docker logs spark-master
```

**Câu 11:** *(Ap)* Viết lệnh `curl` tải tập dữ liệu mẫu Titanic về thư mục `data/raw/sample.csv`.
- **Lệnh Terminal:**
```bash
curl -o data/raw/sample.csv https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv
```

**Câu 12:** *(Ap)* Viết lệnh sao chép tệp `sample.csv` từ máy tính vật lý vào thư mục `/opt/bitnami/spark/data/` bên trong container `spark-master`.
- **Lệnh Docker:**
```bash
docker cp data/raw/sample.csv spark-master:/opt/bitnami/spark/data/
```

**Câu 13:** *(Ap)* Viết lệnh dừng và xóa toàn bộ cụm Spark cùng các ổ đĩa ảo (Volumes) đã tạo.
- **Lệnh Docker:**
```bash
docker compose down -v
```

**Câu 14:** *(Ap)* Cho biết địa chỉ URL kết nối mặc định của Spark Master được sử dụng bởi các ứng dụng Spark Client là gì.
- **Trả lời:**
  - `spark://spark-master:7077` (hoặc `spark://localhost:7077` tùy cấu hình mạng Docker).

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Khi khởi động cụm Spark bằng Docker, nếu Worker không thể kết nối đến Master (trạng thái Worker không xuất hiện trên UI 8080), hãy chỉ ra 2 nguyên nhân kỹ thuật phổ biến nhất và cách xử lý.
- **Trả lời:**
  - *Nguyên nhân 1: Sai lệch cấu hình biến môi trường `SPARK_MASTER_URL`.* Worker trỏ sai tên hostname hoặc sai cổng nội bộ `7077`. *Khắc phục:* Đảm bảo khai báo đúng `SPARK_MASTER_URL=spark://spark-master:7077` và cả 2 container cùng nằm trong một mạng ảo Docker Bridge (`networks`).
  - *Nguyên nhân 2: Container Worker khởi động quá nhanh trước khi Master hoàn tất mở cổng 7077.* *Khắc phục:* Sử dụng chỉ thị `depends_on` có kiểm tra healthcheck hoặc cấu hình cơ chế tự động thử lại kết nối (`SPARK_WORKER_OPTS="-Dspark.worker.retry=true"`).

**Câu 16:** *(An/Ev)* Hiện tượng gì sẽ xảy ra nếu lập trình viên cấu hình tổng dung lượng RAM cấp phát cho các container Spark vượt quá dung lượng RAM vật lý của máy chủ?
- **Trả lời:**
  - Hệ điều hành máy chủ sẽ xảy ra hiện tượng **Memory Thrashing** khi phải liên tục chuyển đổi dữ liệu giữa RAM và ổ cứng (Swap Space), khiến toàn bộ hệ thống bị đơ/lag nghiêm trọng.
  - Khi bộ nhớ ảo cạn kiệt, cơ chế bảo vệ của Linux Kernel (OOM Killer - Out of Memory Killer) sẽ tự động kích hoạt và cưỡng bức tiêu diệt (Kill) tiến trình Java của Spark Worker hoặc Docker daemon, khiến các Job đang chạy bị sập hoàn toàn.

**Câu 17:** *(An/Ev)* Doanh nghiệp cần chạy báo cáo phân tích doanh thu từ 500 triệu dòng giao dịch mỗi đêm. Tác vụ này thuộc loại Batch hay Stream? Tại sao sử dụng Spark lại hiệu quả vượt trội hơn RDBMS?
- **Trả lời:**
  - Tác vụ này thuộc **Batch Processing** vì chạy theo chu kỳ định kỳ (mỗi đêm) trên tập dữ liệu đóng của ngày hôm trước.
  - *Spark vượt trội hơn RDBMS:*
    1. Spark phân chia 500 triệu dòng thành nhiều phân vùng (Partitions) và tính toán song song trên hàng chục CPU cores/máy chủ trên RAM.
    2. RDBMS chỉ xử lý trên 1 máy đơn lẻ, phải liên tục quét qua các bảng chỉ mục B-Tree khổng lồ trên đĩa cứng gây nghẽn I/O, thời gian chạy có thể mất vài giờ so với vài chục giây của Spark.

**Câu 18:** *(An/Ev)* Phân tích ưu thế của việc sử dụng Public Cloud so với On-Premise đối với một công ty khởi nghiệp (Startup) công nghệ khi triển khai cụm Spark.
- **Trả lời:**
  - *Thời gian ra mắt sản phẩm (Time-to-Market):* Khởi tạo cụm Spark phân tán trên AWS EMR hay Databricks chỉ mất 5 phút, trong khi tự mua sắm lắp đặt phần cứng On-Premise mất nhiều tháng.
  - *Tối ưu hóa dòng tiền (CapEx sang OpEx):* Không cần vốn đầu tư hàng tỷ đồng mua máy chủ ban đầu; chỉ trả tiền theo số phút chạy thực tế của Job (Job kết thúc thì tắt cụm, chi phí = 0đ).

**Câu 19:** *(An/Ev)* Trong các đợt Siêu khuyến mãi (như Black Friday), giải thích vai trò của Apache Kafka khi đặt làm bộ đệm phía trước hệ thống lưu trữ phân tán HDFS.
- **Trả lời:**
  - Vào ngày Black Friday, lượng đơn hàng gửi về tăng đột biến gấp 50 lần bình thường (lên đến hàng trăm ngàn lượt/giây). Nếu đẩy trực tiếp vào HDFS, số lượng kết nối ghi đồng thời sẽ đánh sập NameNode và DataNodes.
  - **Apache Kafka** đóng vai trò như một hồ chứa đệm siêu bền vững (Buffer & Shock Absorber). Kafka hấp thụ toàn bộ lưu lượng khổng lồ tức thời vào bộ nhớ đệm phân tán với độ trễ thấp, sau đó các tiến trình tiêu thụ (Spark Streaming/Flume) sẽ rút dữ liệu từ từ theo đúng công suất tối đa của HDFS mà không làm nghẽn hay sập hệ thống lưu trữ.

**Câu 20:** *(An/Ev)* Thiết kế kiến trúc phân luồng xử lý dữ liệu cho hệ thống Camera Giao thông Đô thị kết hợp giữa Spark Streaming (xử lý luồng) và Batch Processing (xử lý lô).
- **Trả lời:**
  - *Luồng thời gian thực (Spark Streaming):* Tiếp nhận luồng sự kiện nhận diện biển số xe từ Camera biên qua Kafka, đối chiếu ngay lập tức trong 1 giây với cơ sở dữ liệu biển số xe trộm cắp hoặc xe vượt đèn đỏ để gửi cảnh báo tự động cho lực lượng CSGT tại hiện trường (Phạt nguội tức thời).
  - *Luồng xử lý lô (Batch Processing):* Lưu toàn bộ dữ liệu lưu thông thô trong ngày vào Data Lake (HDFS/S3). Hàng đêm, cụm Spark chạy các Job xử lý lô để tổng hợp mật độ phương tiện theo khung giờ, thống kê tuyến đường hay ùn tắc để phục vụ quy hoạch giao thông của Sở Giao thông Vận tải.

---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
- **Điểm đánh giá:** **10/10**
- **Nhận xét:** Bài làm trình bày xuất sắc và chuẩn xác toàn bộ kiến trúc tính toán phân tán (Hadoop vs Spark), cơ chế In-memory computing, quy trình triển khai cụm Spark qua Docker Compose và các câu lệnh CLI quản trị. Tư duy phân biệt Batch/Stream Processing và thiết kế hệ thống thực tế (Camera giao thông, Black Friday) đạt điểm tuyệt đối.

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** *Trong kiến trúc của Apache Spark, sự khác biệt cốt lõi về vai trò và vòng đời giữa Spark Driver Program và các Spark Executors là gì? Điều gì sẽ xảy ra nếu Driver Program bị sập giữa chừng khi Job đang thực thi?*
- **Trả lời:** *Spark Driver đóng vai trò là 'bộ não' trung tâm: nó duy trì SparkSession, chuyển đổi code của người dùng thành đồ thị tính toán DAG, lập lịch và phân bổ các Tasks cho các Executors. Các Spark Executors là các tiến trình công nhân nằm trên các Worker Nodes chỉ làm nhiệm vụ tính toán dữ liệu và lưu cache trong RAM. Nếu một Executor bị chết, Driver chỉ việc phân bổ lại Task cho Executor khác. Nhưng nếu **Driver Program bị sập**, toàn bộ ứng dụng Spark sẽ lập tức bị hủy bỏ (Job Fail) vì đồ thị DAG và trạng thái điều phối toàn cục bị mất hoàn toàn (Single Point of Failure của Application).*

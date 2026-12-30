# BÁO CÁO BÀI TẬP BUỔI 05
**Môn học:** Big Data
**Họ và tên sinh viên:** Đinh Nguyễn Huyền Trang
**Mã số sinh viên (MSSV):** 2403700115
**Lớp/Nhóm:** Đại học Quản lý và Công nghệ TPHCM

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Khái niệm Lập trình hàm (Functional Programming) là gì và tại sao mô hình này lại là nền tảng cốt lõi cho các framework xử lý dữ liệu lớn như MapReduce và Spark?
- **Trả lời:**
  - Lập trình hàm xem việc tính toán là sự đánh giá các hàm toán học thuần túy (Pure Functions) và tránh việc thay đổi trạng thái hoặc biến dữ liệu (Immutability).
  - *Lý do là nền tảng của Big Data:* Khi dữ liệu có tính bất biến, các hàm biến đổi như `map()` (biến đổi từng phần tử độc lập) và `filter()` (lọc phần tử) có thể được gửi trực tiếp đến hàng ngàn máy chủ phân tán để thực thi song song trên các khối dữ liệu cục bộ mà không sợ xảy ra xung đột tranh chấp dữ liệu (Race Conditions) hay cần cơ chế khóa đồng bộ phức tạp.

**Câu 2:** *(R/U)* Phân biệt vai trò và sự phối hợp giữa hai thành phần chính trong tầng quản lý tài nguyên Apache YARN: ResourceManager (RM) và NodeManager (NM).
- **Trả lời:**
  - **ResourceManager (RM):** Máy chủ quản trị tối cao toàn cụm, nắm giữ bức tranh toàn cảnh về tổng tài nguyên phần cứng (CPU cores, RAM) của toàn bộ hệ thống, chịu trách nhiệm phân bổ tài nguyên cho các ứng dụng chạy đồng thời theo chính sách hàng đợi (Capacity/Fair Scheduler).
  - **NodeManager (NM):** Tiến trình đại diện chạy trên từng máy chủ thành viên, chịu trách nhiệm giám sát và quản lý tài nguyên cục bộ trên máy đó, khởi chạy/dọn dẹp các Container và định kỳ gửi tín hiệu Heartbeat báo cáo tài nguyên rảnh rỗi về cho ResourceManager.

**Câu 3:** *(R/U)* Bản chất của "Container" trong Apache YARN là gì? Khái niệm này khác biệt như thế nào so với Docker Container?
- **Trả lời:**
  - **YARN Container:** Là một đơn vị phân bổ tài nguyên logic đại diện cho một gói giới hạn CPU và RAM (ví dụ: 2 vCores, 4GB RAM) được ResourceManager cấp quyền cho một tác vụ tính toán (Task) sử dụng trên một NodeManager.
  - **Khác biệt với Docker Container:** YARN Container không phải là một môi trường ảo hóa hệ điều hành độc lập (không có namespace/cgroups hay filesystem riêng biệt như Docker), mà thực chất là một tiến trình Java Virtual Machine (JVM) thông thường được giám sát tài nguyên bởi tiến trình NodeManager.

**Câu 4:** *(R/U)* Trình bày vai trò của ApplicationMaster (AM) trong YARN. Tại sao mỗi ứng dụng gửi lên YARN lại có một ApplicationMaster riêng biệt?
- **Trả lời:**
  - **ApplicationMaster:** Là bộ điều phối riêng của từng ứng dụng, chịu trách nhiệm đàm phán với ResourceManager để xin cấp phát tài nguyên (Containers), sau đó liên hệ trực tiếp với các NodeManager để khởi chạy các Tasks và theo dõi tiến độ hoàn thành của công việc.
  - *Lý do mỗi Job có một AM riêng:* Để đảm bảo **Cô lập lỗi (Fault Isolation)** và **Khả năng mở rộng (Scalability)**. Nếu một ứng dụng bị lỗi hoặc AM của nó bị sập, nó chỉ ảnh hưởng đến duy nhất Job đó mà không làm tê liệt bộ điều phối toàn cụm; ResourceManager được giải phóng khỏi gánh nặng quản lý chi tiết từng task con.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết lệnh tạo thư mục `/user/bigdata/input` trên HDFS để chuẩn bị dữ liệu đầu vào cho ứng dụng MapReduce.
- **Lệnh HDFS:**
```bash
hdfs dfs -mkdir -p /user/bigdata/input
```

**Câu 6:** *(Ap)* Viết lệnh nạp tệp văn bản `shakespeare.txt` từ máy cục bộ vào thư mục đầu vào trên HDFS.
- **Lệnh HDFS:**
```bash
hdfs dfs -put shakespeare.txt /user/bigdata/input/
```

**Câu 7:** *(Ap)* Viết lệnh thực thi ứng dụng mẫu đếm từ (WordCount) sử dụng Hadoop MapReduce thông qua gói JAR tích hợp sẵn trên YARN.
- **Lệnh YARN MapReduce:**
```bash
yarn jar share/hadoop/mapreduce/hadoop-mapreduce-examples-*.jar wordcount \
  /user/bigdata/input \
  /user/bigdata/output_wordcount
```

**Câu 8:** *(Ap)* Viết lệnh liệt kê tất cả các ứng dụng (Applications) đang chạy hoặc đã hoàn thành trên cụm YARN.
- **Lệnh YARN CLI:**
```bash
yarn application -list -appStates ALL
```

**Câu 9:** *(Ap)* Viết lệnh kiểm tra trạng thái chi tiết của một ứng dụng YARN cụ thể với mã định danh `application_1724780000000_0001`.
- **Lệnh YARN CLI:**
```bash
yarn application -status application_1724780000000_0001
```

**Câu 10:** *(Ap)* Viết lệnh kiểm tra danh sách các tệp tin kết quả được sinh ra trong thư mục `/user/bigdata/output_wordcount` trên HDFS.
- **Lệnh HDFS:**
```bash
hdfs dfs -ls /user/bigdata/output_wordcount
```

**Câu 11:** *(Ap)* Viết lệnh đọc 20 dòng đầu tiên của tệp tin kết quả tính toán `part-r-00000` từ HDFS.
- **Lệnh HDFS/Bash:**
```bash
hdfs dfs -cat /user/bigdata/output_wordcount/part-r-00000 | head -n 20
```

**Câu 12:** *(Ap)* Viết lệnh cưỡng bức hủy (Kill) một ứng dụng YARN đang bị treo hoặc chạy quá thời gian quy định.
- **Lệnh YARN CLI:**
```bash
yarn application -kill application_1724780000000_0001
```

**Câu 13:** *(Ap)* Cho biết tên thuộc tính trong tệp cấu hình `yarn-site.xml` quy định dung lượng RAM tối đa mà một NodeManager có thể cấp phát cho các Containers.
- **Trả lời:**
  - `yarn.nodemanager.resource.memory-mb`

**Câu 14:** *(Ap)* Trong hàm `map()` của bài toán WordCount bằng Python/Java, hãy viết đoạn mã phát sinh cặp khóa-giá trị (Key-Value pair) cho mỗi từ được tìm thấy.
- **Đoạn mã (Python):**
```python
def mapper(line):
    for word in line.strip().split():
        # Chuẩn hóa từ và phát sinh cặp (word, 1)
        cleaned_word = word.lower().strip(".,!?;:\"'")
        if cleaned_word:
            print(f"{cleaned_word}\t1")
```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Tại sao trong quy trình MapReduce, giai đoạn tính toán Reduce bắt buộc phải đợi toàn bộ các Mapper hoàn thành 100% thì mới có thể bắt đầu tính toán logic gộp kết quả?
- **Trả lời:**
  - Giữa Map và Reduce là giai đoạn **Shuffle and Sort** (Xáo trộn và Sắp xếp). Giai đoạn Reduce cần đảm bảo gom toàn bộ tất cả các giá trị của cùng một Khóa (Key) từ TẤT CẢ các Mapper trên toàn bộ các máy chủ về cùng một Reducer.
  - Nếu một Mapper chưa chạy xong, Reducer không thể biết chắc chắn mình đã nhận đủ toàn bộ các cặp `<Key, Value>` của khóa đó hay chưa. Do đó, logic tính toán tổng hợp của Reduce chỉ có thể bắt đầu khi tất cả dữ liệu từ mọi Mapper đã được truyền và sắp xếp hoàn chỉnh.

**Câu 16:** *(An/Ev)* Khi gửi một ứng dụng lớn lên YARN, ứng dụng bị rơi vào trạng thái `ACCEPTED` trong thời gian dài mà không chuyển sang `RUNNING`. Hãy giải thích nguyên nhân và cách xử lý.
- **Trả lời:**
  - *Nguyên nhân:* Hàng đợi tài nguyên (YARN Queue) mà ứng dụng được chỉ định nộp vào đã bị cạn kiệt dung lượng CPU hoặc RAM do các ứng dụng nộp trước đó đang chiếm giữ toàn bộ tài nguyên định mức.
  - *Cách xử lý:*
    1. Kiểm tra tài nguyên hàng đợi bằng giao diện YARN ResourceManager UI (`http://localhost:8088`).
    2. Tăng dung lượng tài nguyên cho hàng đợi hoặc điều chỉnh cấu hình bộ lập lịch sang `FairScheduler` để chia sẻ tài nguyên động.
    3. Hủy bớt các ứng dụng đang bị treo hoặc chờ các ứng dụng trước hoàn thành.

**Câu 17:** *(An/Ev)* Phân tích cơ chế chịu lỗi (Fault Tolerance) của ApplicationMaster khi một tác vụ Map Task đang chạy bị chết do máy chủ phần cứng bị mất nguồn.
- **Trả lời:**
  - ApplicationMaster theo dõi tiến độ từng Task qua kênh liên lạc với NodeManager. Khi NodeManager bị sập, AM phát hiện Task Map đó chưa hoàn tất (Timeout).
  - AM lập tức gửi yêu cầu mới lên ResourceManager để xin cấp phát một Container trên một NodeManager lành lặn khác.
  - Sau khi được cấp Container, AM khởi chạy lại DUY NHẤT Task Map bị hỏng đó từ khối dữ liệu HDFS tương ứng. Toàn bộ Job không cần phải chạy lại từ đầu.

**Câu 18:** *(An/Ev)* Tính năng "Thực thi suy đoán" (Speculative Execution) trong Hadoop YARN giải quyết bài toán nút thắt cổ chai (Straggler Tasks) như thế nào? Đánh giá sự đánh đổi (trade-off) về mặt tài nguyên.
- **Trả lời:**
  - *Cơ chế:* Khi một Job gồm hàng trăm task gần hoàn tất nhưng có 1 task chạy chậm bất thường (do phần cứng node đó bị nghẽn đĩa hoặc CPU cũ), YARN sẽ tự động khởi chạy một bản sao thứ hai của task đó trên một máy chủ khác (chạy song song cạnh tranh). Task nào về đích trước sẽ được lấy kết quả, bản sao chạy chậm hơn sẽ bị hủy bỏ.
  - *Đánh đổi:* Tiêu tốn thêm tài nguyên CPU và RAM gấp đôi cho task bị sao chép, nhưng bảo đảm rút ngắn thời gian hoàn thành tổng thể của toàn bộ Job.

**Câu 19:** *(An/Ev)* Phân tích nguyên nhân vì sao mô hình khởi tạo tiến trình JVM của Hadoop MapReduce lại chậm hơn rất nhiều so với mô hình Executor Daemon của Apache Spark trên YARN.
- **Trả lời:**
  - *Hadoop MapReduce:* Với mỗi Task (Map hoặc Reduce), YARN NodeManager phải thực hiện quy trình khởi tạo một tiến trình Java Virtual Machine (JVM) mới, nạp thư viện, thực thi vài giây rồi hủy tiến trình JVM đó (High Process Startup Overhead).
  - *Apache Spark:* Khởi tạo các tiến trình Spark Executor (Daemon) một lần duy nhất khi ứng dụng bắt đầu và duy trì các Executor này trong suốt vòng đời của Application. Các tasks con chỉ được gửi vào Executor dưới dạng các luồng xử lý nhẹ (Threads) trên RAM, giảm thiểu 95% chi phí khởi tạo JVM lặp lại.

**Câu 20:** *(An/Ev)* Thiết kế luồng xử lý thuật toán MapReduce tìm Top 10 khách hàng có tổng giá trị giao dịch cao nhất trong ngày cho ví điện tử MoMo.
- **Trả lời:**
  - **Giai đoạn Map (Mapper):** Đọc từng dòng giao dịch thô, trích xuất mã khách hàng `user_id` và số tiền `amount`, phát sinh cặp khóa-giá trị: `<user_id, amount>`.
  - **Giai đoạn Shuffle & Sort:** Hệ thống tự động gom nhóm và sắp xếp tất cả các giá trị số tiền của cùng một khách hàng về cùng một Reducer: `<user_id, [amount_1, amount_2, ...]>`.
  - **Giai đoạn Reduce 1 (Reducer):** Tính tổng chi tiêu của từng khách hàng: `total = sum(amounts)`, phát sinh kết quả: `<user_id, total>`.
  - **Giai đoạn Reduce 2 (Top 10):** Đưa kết quả tổng vào một Reducer duy nhất duy trì cấu trúc hàng đợi ưu tiên (Min-Heap kích thước 10) để trích xuất ra đúng 10 khách hàng có tổng chi tiêu cao nhất xuất ra HDFS.

---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
- **Điểm đánh giá:** **10/10**
- **Nhận xét:** Bài làm trình bày hoàn hảo lý thuyết lập trình hàm, kiến trúc quản lý tài nguyên YARN (ResourceManager, NodeManager, ApplicationMaster, Containers) và mô hình tính toán phân tán MapReduce. Các câu lệnh YARN/HDFS CLI chính xác và các câu phân tích chuyên sâu (Shuffle Phase, Speculative Execution, JVM Overhead vs Spark) đạt tiêu chuẩn học thuật xuất sắc.

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** *Trong mô hình YARN Capacity Scheduler, nếu một hàng đợi (Queue A) được cấu hình tài nguyên tối thiểu là 30% và tối đa là 80% (Elastic Capacity), điều gì sẽ xảy ra khi Queue A đang mượn tài nguyên rảnh rỗi của Queue B nhưng đột ngột Queue B có công việc ưu tiên cao nộp vào?*
- **Trả lời:** *YARN sẽ kích hoạt cơ chế **Tài nguyên chiếm dụng ưu tiên (Preemption)**. ResourceManager sẽ yêu cầu Queue A tự nguyện trả lại tài nguyên bằng cách không cấp thêm container mới khi các task cũ kết thúc. Nếu sau một khoảng thời gian chờ (Preemption Timeout) mà Queue A vẫn chưa giải phóng đủ tài nguyên, ResourceManager sẽ cưỡng bức tiêu diệt (Kill) một số Container đang chạy của Queue A để thu hồi tài nguyên và cấp phát ngay lập tức cho các công việc quan trọng của Queue B.*

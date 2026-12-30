# BÁO CÁO BÀI TẬP BUỔI 04
**Môn học:** Big Data
**Họ và tên sinh viên:** Đinh Nguyễn Huyền Trang
**Mã số sinh viên (MSSV):** 2403700115
**Lớp/Nhóm:** Đại học Quản lý và Công nghệ TPHCM

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Tại sao NameNode trong kiến trúc HDFS lại lưu trữ toàn bộ cây thư mục và siêu dữ liệu (Metadata) trực tiếp trên bộ nhớ RAM? Rủi ro lớn nhất của thiết kế này là gì?
- **Trả lời:**
  - *Lý do lưu trên RAM:* Để đảm bảo tốc độ phản hồi truy vấn vị trí khối dữ liệu (Block Locations) cực nhanh (độ trễ dưới mili-giây) khi hàng ngàn Client cùng lúc đọc/ghi dữ liệu phân tán.
  - *Rủi ro lớn nhất:*
    1. Giới hạn dung lượng quản lý bởi kích thước RAM vật lý của NameNode (mỗi tệp tin/khối dữ liệu tiêu tốn ~150 byte RAM trong NameNode). Hàng trăm triệu tệp tin nhỏ sẽ làm cạn kiệt RAM NameNode (**Small Files Problem**).
    2. Dữ liệu trên RAM dễ bay hơi khi mất điện đột ngột, do đó NameNode bắt buộc phải có cơ chế lưu snapshot (`fsimage`) và nhật ký chỉnh sửa (`edits log`) xuống đĩa cứng bền vững.

**Câu 2:** *(R/U)* Giải thích triết lý thiết kế "Ghi một lần, Đọc nhiều lần" (WORM - Write Once, Read Many) của hệ thống tệp phân tán HDFS.
- **Trả lời:**
  - HDFS được tối ưu cho các bài toán phân tích dữ liệu lớn theo lô: dữ liệu sau khi được tạo ra và nạp vào HDFS sẽ không bao giờ bị chỉnh sửa nội dung ở giữa tệp tin (không hỗ trợ in-place random updates), mà chỉ cho phép ghi thêm vào cuối tệp (Append-only) hoặc đọc tuần tự nhiều lần.
  - *Lợi ích:* Đơn giản hóa cơ chế quản lý dữ liệu phân tán, loại bỏ hoàn toàn nhu cầu về cơ chế khóa phân tán phức tạp (Distributed Locking), tối ưu hóa thông lượng truyền dữ liệu tối đa cho các công cụ tính toán như MapReduce/Spark.

**Câu 3:** *(R/U)* Trình bày nhiệm vụ của Secondary NameNode. Tại sao Secondary NameNode lại KHÔNG PHẢI là một máy chủ dự phòng nóng (Hot Standby) thay thế cho NameNode khi bị sập?
- **Trả lời:**
  - *Nhiệm vụ:* Secondary NameNode định kỳ (theo thời gian hoặc kích thước log) tải tệp `fsimage` và `edits log` từ NameNode chính về, thực hiện việc gộp (Checkpointer Merge) hai tệp này thành một tệp `fsimage.ckpt` mới rồi gửi ngược lại cho NameNode chính, giúp ngăn `edits log` phình to vô hạn.
  - *Không phải là Hot Standby:* Vì Secondary NameNode chỉ thực hiện gộp định kỳ (thường là 1 giờ/lần). Trạng thái dữ liệu của nó luôn bị trễ so với thời gian thực của NameNode chính. Nếu NameNode chính sập, Secondary NameNode không thể tự động lên làm Master (Failover) ngay lập tức mà cần can thiệp thủ công để khôi phục dữ liệu từ snapshot gần nhất (vẫn bị mất một phần edits log mới nhất).

**Câu 4:** *(R/U)* Cơ chế phát hiện và xử lý lỗi khi một DataNode bị mất kết nối (Dead Node) diễn ra như thế nào trong HDFS?
- **Trả lời:**
  - Các DataNode định kỳ gửi tín hiệu nhịp tim (**Heartbeat**) về NameNode mỗi 3 giây một lần.
  - Nếu NameNode không nhận được Heartbeat từ một DataNode trong khoảng thời gian quy định (mặc định là 10 phút 30 giây), NameNode sẽ tuyên bố DataNode đó đã chết (Dead Node).
  - NameNode kiểm tra danh sách các khối dữ liệu (Blocks) từng nằm trên DataNode bị chết, nhận thấy các khối này rơi vào trạng thái thiếu bản sao (**Under-replicated**), và tự động ra lệnh cho các DataNode còn sống khác sao chép (Replicate) các khối đó sang những DataNode lành lặn để khôi phục đủ hệ số nhân bản (`Replication Factor`) quy định.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết lệnh kiểm tra trạng thái hoạt động của container NameNode trong Docker.
- **Lệnh Terminal:**
```bash
docker ps | grep namenode
```

**Câu 6:** *(Ap)* Viết lệnh liệt kê tất cả các tệp tin và thư mục ở thư mục gốc của HDFS.
- **Lệnh HDFS:**
```bash
hdfs dfs -ls /
```

**Câu 7:** *(Ap)* Viết lệnh tạo một cây thư mục mới `/user/bigdata/data` trên HDFS.
- **Lệnh HDFS:**
```bash
hdfs dfs -mkdir -p /user/bigdata/data
```

**Câu 8:** *(Ap)* Viết lệnh đẩy một tệp tin `sample.csv` từ máy tính cục bộ lên thư mục `/user/bigdata/data/` trên HDFS.
- **Lệnh HDFS:**
```bash
hdfs dfs -put sample.csv /user/bigdata/data/
```

**Câu 9:** *(Ap)* Viết lệnh xem toàn bộ nội dung của tệp `sample.csv` trực tiếp từ HDFS ra màn hình terminal.
- **Lệnh HDFS:**
```bash
hdfs dfs -cat /user/bigdata/data/sample.csv
```

**Câu 10:** *(Ap)* Viết lệnh kiểm tra hệ số nhân bản (Replication Factor) hiện tại của tệp `sample.csv` trên HDFS.
- **Lệnh HDFS:**
```bash
hdfs dfs -stat "%r" /user/bigdata/data/sample.csv
```

**Câu 11:** *(Ap)* Viết lệnh thay đổi hệ số nhân bản của tệp `sample.csv` trên HDFS thành `1`.
- **Lệnh HDFS:**
```bash
hdfs dfs -setrep -w 1 /user/bigdata/data/sample.csv
```

**Câu 12:** *(Ap)* Viết lệnh tải (download) tệp `sample.csv` từ HDFS về thư mục `/tmp/downloaded_sample.csv` trên máy cục bộ.
- **Lệnh HDFS:**
```bash
hdfs dfs -get /user/bigdata/data/sample.csv /tmp/downloaded_sample.csv
```

**Câu 13:** *(Ap)* Viết lệnh quản trị HDFS để kiểm tra báo cáo tình trạng toàn bộ cụm (Cluster Health Report).
- **Lệnh Quản trị:**
```bash
hdfs dfsadmin -report
```

**Câu 14:** *(Ap)* Viết lệnh xóa an toàn tệp tin `sample.csv` khỏi HDFS.
- **Lệnh HDFS:**
```bash
hdfs dfs -rm /user/bigdata/data/sample.csv
```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Cho một tệp tin dung lượng 3.5 MB được nạp lên HDFS với kích thước khối Block Size = 1 MB và hệ số nhân bản Replication Factor = 2. Hãy tính số lượng khối dữ liệu được tạo ra và tổng dung lượng lưu trữ thực tế trên các đĩa cứng DataNodes.
- **Trả lời:**
  - *Số lượng khối dữ liệu:*
    + Khối 1: 1.0 MB
    + Khối 2: 1.0 MB
    + Khối 3: 1.0 MB
    + Khối 4: 0.5 MB (HDFS chỉ chiếm dung lượng thực tế, không lãng phí 1MB đầy đủ cho khối cuối).
    + Tổng cộng có **4 khối dữ liệu (Blocks)**.
  - *Tổng dung lượng thực tế trên đĩa:* Với `Replication Factor = 2`, mỗi khối được nhân bản thành 2 bản sao:
    + `Tổng dung lượng = 3.5 MB × 2 = 7.0 MB`.

**Câu 16:** *(An/Ev)* Phân tích kết quả trả về từ lệnh kiểm tra toàn vẹn tệp tin `hdfs fsck /user/bigdata/data/sample.csv -files -blocks -locations`.
- **Trả lời:**
  - Lệnh này in ra chi tiết trạng thái sức khỏe của tệp:
    1. Mã định danh duy nhất của từng khối dữ liệu vật lý (Block ID: dạng `blk_1073741825_1001`).
    2. Kích thước thực tế của từng block.
    3. Địa chỉ IP và Hostname của các DataNodes đang lưu trữ từng bản sao của block đó.
    4. Trạng thái toàn vẹn chung: `HEALTHY` (Đầy đủ bản sao) hoặc `CORRUPT` (Khối bị lỗi) hoặc `Under-replicated` (Thiếu bản sao).

**Câu 17:** *(An/Ev)* Trong cụm HDFS có 3 DataNodes với Replication Factor = 2. Khi một DataNode bị mất kết nối mạng đột ngột, hiện tượng gì xảy ra với các tệp tin và Client có đọc được dữ liệu bình thường không?
- **Trả lời:**
  - Trạng thái các khối dữ liệu nằm trên node bị ngắt kết nối chuyển sang **Under-replicated** (chỉ còn 1 bản sao thay vì 2 bản sao quy định).
  - Client **VẪN ĐỌC DỮ LIỆU HOÀN TOÀN BÌNH THƯỜNG** từ bản sao thứ 2 đang nằm an toàn trên DataNode còn lại mà không gặp bất kỳ lỗi gián đoạn dịch vụ nào.

**Câu 18:** *(An/Ev)* Sau khi NameNode đã tự động nhân bản đủ số bản sao sang DataNode khác, nếu DataNode bị sự cố lúc trước bất ngờ kết nối lại cụm, HDFS xử lý hiện tượng "Thừa bản sao" (Over-replicated) như thế nào?
- **Trả lời:**
  - Khi DataNode cũ tái kết nối và gửi báo cáo Block Report về NameNode, NameNode phát hiện một số khối dữ liệu đang có 3 bản sao trong khi cấu hình chỉ yêu cầu 2 (Over-replicated).
  - NameNode sẽ tự động chọn một bản sao để ra lệnh cho DataNode tương ứng xóa bỏ, khôi phục số lượng bản sao về đúng con số 2 để tiết kiệm dung lượng đĩa cứng.

**Câu 19:** *(An/Ev)* Phân tích ý nghĩa và rủi ro của tham số `-skipTrash` khi thực hiện lệnh xóa tệp tin `hdfs dfs -rm -skipTrash`.
- **Trả lời:**
  - *Ý nghĩa:* Tham số `-skipTrash` ép HDFS xóa vĩnh viễn tệp tin và giải phóng dung lượng đĩa ngay lập tức, bỏ qua thư mục Thùng rác (`.Trash`).
  - *Rủi ro nghiêm trọng:* Trong môi trường sản xuất (Production), nếu kỹ sư gõ nhầm đường dẫn thư mục dữ liệu quan trọng có kèm `-skipTrash`, toàn bộ dữ liệu sẽ bị xóa không thể khôi phục (Irreversible Data Loss). Tuyệt đối không sử dụng tham số này trong các script tự động.

**Câu 20:** *(An/Ev)* Trình bày cơ chế Write-Ahead Log (WAL / `edits log`) kết hợp với `fsimage` giúp NameNode khôi phục lại trạng thái hệ thống tệp tin sau sự cố khởi động lại như thế nào.
- **Trả lời:**
  - Mọi thao tác thay đổi cấu trúc tệp (tạo, sửa, xóa, đổi tên) được NameNode ghi tuần tự vào tệp nhật ký `edits log` trên đĩa trước khi cập nhật vào RAM.
  - Khi NameNode khởi động lại:
    1. NameNode nạp tệp snapshot trạng thái ổn định gần nhất (`fsimage`) vào bộ nhớ RAM.
    2. NameNode thực thi lại tuần tự các thay đổi đã ghi nhận trong tệp `edits log` kể từ thời điểm tạo `fsimage`.
    3. Sau khi chạy hết `edits log`, trạng thái cây thư mục trong RAM của NameNode được khôi phục chính xác 100% về thời điểm ngay trước khi tắt máy.

---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
- **Điểm đánh giá:** **10/10**
- **Nhận xét:** Bài làm thể hiện sự am hiểu tường tận về cấu trúc kiến trúc bên trong của HDFS (NameNode, DataNode, Secondary NameNode, Heartbeat, Blocks, fsimage & edits log). Các câu lệnh CLI thực hành chính xác và các bài toán phân tích độ bền vững, tính toán dung lượng block đạt chuẩn học thuật xuất sắc.

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** *Trong hệ thống HDFS HA (High Availability) sử dụng hai NameNode (Active NameNode và Standby NameNode) kết hợp với cụm Quorum Journal Nodes (QJM), hiện tượng 'Split-Brain' (Cả 2 NameNode cùng tưởng mình là Active) được ngăn chặn bằng cơ chế nào?*
- **Trả lời:** *Hiện tượng Split-Brain được ngăn chặn bằng cơ chế **Fencing** và kiến trúc Quorum Journal Nodes (QJM). Khi xảy ra phân mảnh mạng, ZooKeeper Failover Controller (ZKFC) chỉ cho phép một NameNode nắm khóa phân tán (Active Lock). Đồng thời, cụm QJM chỉ chấp nhận ghi edits log từ NameNode nào có kỷ nguyên bầu cử (`Epoch Number`) cao nhất. Nếu Active NameNode cũ bị cô lập mạng nhưng vẫn cố ghi, QJM sẽ từ chối; ngoài ra, cơ chế Fencing (như ngắt cổng mạng hoặc tắt nguồn từ xa qua SSH/IPMI) sẽ được kích hoạt để cô lập hoàn toàn NameNode cũ trước khi Standby NameNode chính thức tiếp quản.*

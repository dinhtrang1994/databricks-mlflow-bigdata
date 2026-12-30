# BÁO CÁO BÀI TẬP BUỔI 08
**Môn học:** Big Data Ingestion
**Họ và tên sinh viên:** Đinh Nguyễn Huyền Trang
**Mã số sinh viên (MSSV):** 2403700115
**Lớp/Nhóm:** Đại học Quản lý và Công nghệ TPHCM

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Apache NiFi được xây dựng dựa trên mô hình lý thuyết nào? Giải thích khái niệm "FlowFile", "Processor" và "Connection" trong mô hình này.
- **Trả lời:**
  - **Mô hình lý thuyết:** Apache NiFi được thiết kế dựa trên mô hình **Lập trình theo luồng dữ liệu (Flow-Based Programming - FBP)**. Tưởng tượng như một bưu điện tự động: dữ liệu là các phong bì thư, nhân viên là các bộ xử lý, và khay đựng thư là các kết nối.
  - **FlowFile:** Đối tượng dữ liệu di chuyển trong hệ thống, gồm 2 phần: *Attributes* (siêu dữ liệu dạng key-value như tên file, kích thước — ghi ngoài bì thư) và *Content* (nội dung dữ liệu thực tế — bên trong phong bì).
  - **Processor:** Khối xử lý thực hiện một nhiệm vụ cụ thể (tạo dữ liệu, trích xuất thuộc tính, chuyển đổi định dạng, định tuyến, ghi tệp...).
  - **Connection:** Đường kết nối có hướng giữa các Processors, đóng vai trò như một khay đựng thư trung gian (Queue) chứa các FlowFile chờ xử lý.

**Câu 2:** *(R/U)* Giải thích khái niệm "Back Pressure" trong Apache NiFi. Tại sao việc cấu hình Back Pressure lại là một bước bắt buộc để bảo vệ hệ thống?
- **Trả lời:**
  - **Back Pressure:** Là cơ chế kiểm soát lưu lượng trên từng Connection. Khi số lượng FlowFile hoặc tổng dung lượng dữ liệu trong hàng đợi chạm đến ngưỡng giới hạn định trước, NiFi sẽ tự động yêu cầu Processor phía trước tạm dừng đẩy thêm dữ liệu — tựa như giới hạn tối đa số thư trong khay đựng để nhân viên phân loại không bị quá tải.
  - **Tầm quan trọng:** Không có Back Pressure, nếu tốc độ sinh dữ liệu nguồn nhanh hơn tốc độ xử lý đích, hàng đợi Connection sẽ tích lũy không giới hạn, làm đầy RAM và Disk, gây sập toàn bộ hệ thống NiFi.

**Câu 3:** *(R/U)* Trình bày tính năng "Data Provenance" (Truy vết dữ liệu) trong NiFi. Tính năng này hỗ trợ như thế nào cho quá trình sửa lỗi và kiểm toán dữ liệu?
- **Trả lời:**
  - **Data Provenance:** Ghi lại toàn bộ lịch sử vòng đời của từng FlowFile từ lúc sinh ra, qua từng Processor biến đổi, đến khi kết thúc (Event-level lineage).
  - **Hỗ trợ gỡ lỗi (Debugging):** Kỹ sư có thể tra cứu chính xác một bản ghi bị lỗi ở bước nào, xem được nội dung dữ liệu trước và sau khi biến đổi để tái hiện và sửa lỗi nhanh chóng.
  - **Kiểm toán dữ liệu (Compliance/Audit):** Cung cấp bằng chứng minh bạch về nguồn gốc dữ liệu phục vụ các quy chuẩn an toàn dữ liệu (GDPR, PCI-DSS).

**Câu 4:** *(R/U)* So sánh sự khác biệt lớn về mặt kiến trúc và công nghệ giữa phiên bản Apache NiFi 1.x và Apache NiFi 2.x mới nhất.
- **Trả lời:**

| Tiêu chí | NiFi 1.x | NiFi 2.x |
|---|---|---|
| **Nền tảng Java** | Java 8/11 | Java 21 (Virtual Threads) |
| **Bảo mật mặc định** | HTTP (không mã hóa) | HTTPS/TLS bắt buộc |
| **Phát triển Processor** | Chỉ Java | Java + Python Processor |
| **Cấu hình cũ** | Giữ lại tất cả | Loại bỏ các thành phần lỗi thời |

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết tệp cấu hình dịch vụ Apache NiFi trong `docker-compose.yml` để khởi chạy container trên cổng 8443.
- **Mã cấu hình YAML:**
```yaml
version: '3'
services:
  nifi-sandbox:
    image: apache/nifi:2.0.0-M2
    container_name: nifi_sandbox
    ports:
      - "8443:8443"
    environment:
      - SINGLE_USER_CREDENTIALS_USERNAME=admin
      - SINGLE_USER_CREDENTIALS_PASSWORD=bigdata_secret_nifi
```

**Câu 6:** *(Ap)* Chụp lại màn hình giao diện NiFi Canvas trống sau khi đăng nhập thành công.
- **Kết quả (Ảnh chụp màn hình):** *(Sinh viên đăng nhập tại `https://localhost:8443/nifi` với tài khoản `admin / bigdata_secret_nifi`, chụp ảnh màn hình NiFi Canvas trắng hiển thị thanh công cụ phía trên)*

**Câu 7:** *(Ap)* Thiết kế luồng xử lý đơn giản: Tự động sinh dữ liệu → Ghi xuống đĩa. Cho biết tên của 2 Processors tương ứng cần dùng.
- **Trả lời:**
  1. `GenerateFlowFile` — Tự động sinh dữ liệu mẫu theo chu kỳ (tựa như máy in phong bì tự động).
  2. `PutFile` — Ghi dữ liệu nhận được vào thư mục trên ổ đĩa (tựa như nhân viên đặt thư vào ngăn tủ).

**Câu 8:** *(Ap)* Cấu hình bộ xử lý sinh dữ liệu tự động `GenerateFlowFile`. Mô tả các bước thực hiện trên giao diện.
- **Mô tả các bước cấu hình:**
  1. Kéo icon Processor từ thanh công cụ vào Canvas, tìm và chọn `GenerateFlowFile`, nhấn **Add**.
  2. Nhấp đúp chuột vào `GenerateFlowFile` → chọn tab **Scheduling**: Đặt *Run Schedule* thành `5 sec`.
  3. Chuyển sang tab **Properties**:
     - Thuộc tính *Custom Text*: Nhập `{ "order_id": 1, "amount": 250 }`.
     - Thuộc tính *Batch Size*: Đặt `1`.
  4. Nhấn **Apply** để lưu cấu hình.

**Câu 9:** *(Ap)* Thực hiện kết nối (Connection) giữa hai Processors. Chỉ ra cách thiết lập mối quan hệ kết nối (Relationship) là `success`.
- **Mô tả cách cấu hình:**
  1. Di chuột vào giữa Processor `GenerateFlowFile` cho đến khi xuất hiện mũi tên màu vàng.
  2. Kéo mũi tên thả sang Processor `PutFile`.
  3. Tại hộp thoại *Create Connection*, trong mục **For Relationships**, tích chọn ô `success`.
  4. Nhấn **Add** để hoàn tất tạo Connection.

**Câu 10:** *(Ap)* Cấu hình cơ chế Back Pressure cho đường kết nối: Giới hạn 10 bản ghi và 10 KB. Chụp ảnh giao diện cấu hình này.
- **Kết quả (Ảnh chụp màn hình):** *(Sinh viên nhấp đúp vào Connection → tab Settings → điền Back Pressure Object Threshold = `10` và Back Pressure Data Size Threshold = `10 KB` → Apply → chụp ảnh màn hình)*

**Câu 11:** *(Ap)* Khởi động Processor 1 và dừng Processor 2. Chụp lại màn hình khi Connection đạt trạng thái bị kích hoạt Back Pressure.
- **Kết quả (Ảnh chụp màn hình):** *(Sinh viên nhấp chuột phải vào `GenerateFlowFile` → Start; giữ `PutFile` ở trạng thái Stop; quan sát đến khi Connection hiển thị `10/10` và thanh tiến độ chuyển màu đỏ → chụp ảnh)*

**Câu 12:** *(Ap)* Mô tả cách cấu hình Processor `PutFile` để ghi dữ liệu nhận được vào thư mục `/opt/nifi/nifi-current/output_data`.
- **Mô tả cách cấu hình:**
  1. Nhấp đúp vào `PutFile` chọn tab **Properties**.
  2. Thuộc tính *Directory*: Điền `/opt/nifi/nifi-current/output_data`.
  3. Thuộc tính *Conflict Resolution Strategy*: Chọn `replace`.
  4. Tại tab **Relationships**, tích chọn *Auto-terminate Relationships* cho cả `failure` và `success`. Nhấn **Apply**.

**Câu 13:** *(Ap)* Viết lệnh Docker để kiểm tra xem các tệp tin dữ liệu đã được ghi thành công vào thư mục vật lý trong container hay chưa.
- **Lệnh Docker:**
```bash
# Liệt kê các file đã được ghi vào thư mục output
docker exec -it nifi_sandbox ls -la /opt/nifi/nifi-current/output_data

# Xem nội dung của file đầu tiên
docker exec -it nifi_sandbox cat /opt/nifi/nifi-current/output_data/*
```

**Câu 14:** *(Ap)* Giải thích cách sử dụng tính năng Process Group để nhóm toàn bộ luồng xử lý trên lại thành một khối duy nhất.
- **Trả lời:**
  - Quét chuột chọn toàn bộ Processors và Connections trên Canvas → Nhấp chuột phải chọn **Group** (hoặc kéo icon Process Group từ thanh công cụ vào Canvas rồi di chuyển các thành phần vào bên trong).
  - Đặt tên cho nhóm (ví dụ: `Ecom_Sales_Pipeline`).
  - Toàn bộ luồng được thu gọn thành một hộp Process Group duy nhất. Tương tự như việc đặt các phòng ban vào một tòa nhà chung, giúp Canvas trực quan, dễ quản lý và có thể áp dụng tham số động (Parameter Context) theo từng môi trường.

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Phân tích sự đánh đổi (trade-off) giữa việc sử dụng công cụ ETL kéo thả trực quan (NiFi) và việc viết code xử lý dữ liệu (Python/Spark).
- **Trả lời:**
  - *Apache NiFi (Low-code):* Trực quan, dễ bảo trì, không cần kỹ năng lập trình cao. Theo dõi Back Pressure, Provenance và trạng thái luồng trực tiếp trên UI. Nhược điểm: không tối ưu cho tính toán phân tán phức tạp trên hàng tỷ dòng (Heavy Transformation).
  - *Lập trình Spark/Python:* Xử lý thuật toán toán học và phân tán cực mạnh. Nhược điểm: Đòi hỏi trình độ lập trình cao, khó quan sát luồng dữ liệu trực quan, khó bảo trì cho người mới.
  - *Khi nên chọn NiFi:* Doanh nghiệp cần thu thập, định tuyến và làm sạch nhẹ từ hàng trăm nguồn (IoT, APIs, Server Logs) về hồ dữ liệu. *Khi nên chọn Spark:* Cần tính toán tổng hợp, Machine Learning hoặc xử lý hàng tỷ dòng phức tạp.

**Câu 16:** *(An/Ev)* Tại sao việc lọc dữ liệu dựa trên thuộc tính (Attributes) lại nhanh và tốn ít bộ nhớ RAM hơn rất nhiều so với việc lọc dựa trên nội dung (Content) của FlowFile?
- **Trả lời:**
  - *Attributes:* Lưu trực tiếp trên RAM dưới dạng cặp Key-Value nhẹ (vài byte). Việc đọc và đánh giá biểu thức (Expression Language) diễn ra tức thì, độ phức tạp O(1), không cần truy cập đĩa cứng.
  - *Content:* Lưu trên đĩa cứng (Content Repository). Muốn lọc theo Content, NiFi phải mở tệp, đọc toàn bộ luồng nhị phân vào RAM (I/O overhead) rồi phân tích cú pháp — tốn nhiều CPU và RAM hơn gấp hàng trăm lần.

**Câu 17:** *(An/Ev)* Nếu hệ thống NiFi bị khởi động lại đột ngột do mất điện, các dữ liệu FlowFile đang nằm trong hàng đợi có bị mất không? Giải thích dựa trên FlowFile Repository và Content Repository.
- **Trả lời:**
  - Dữ liệu **KHÔNG BỊ MẤT** (trong cấu hình mặc định).
  - *FlowFile Repository* sử dụng cơ chế ghi nhật ký Write-Ahead Log (WAL) lưu trạng thái và siêu dữ liệu của từng FlowFile xuống đĩa trước khi xử lý.
  - *Content Repository* lưu nội dung nhị phân thực tế trên các block đĩa cứng.
  - Khi NiFi khởi động lại, nó đọc lại WAL và tái lập chính xác các FlowFile vào đúng hàng đợi Connection, tiếp tục xử lý từ nơi bị gián đoạn.

**Câu 18:** *(An/Ev)* Đường truyền mạng của các chi nhánh vùng sâu vùng xa rất yếu và thường bị ngắt kết nối. Cơ chế cấu hình Back Pressure và bộ đệm trên đĩa của NiFi giúp đảm bảo không bị mất dữ liệu như thế nào?
- **Trả lời:**
  - Khi mạng bị chập chờn, dữ liệu giao dịch phát sinh được NiFi Agent tại chi nhánh lưu an toàn vào **Content Repository trên đĩa cứng cục bộ**.
  - Khi hàng đợi gửi về trung tâm bị đầy (mạng chưa thông), cơ chế **Back Pressure** tại chi nhánh kích hoạt, giữ các FlowFile xếp hàng an toàn trên đĩa cứng cục bộ thay vì tràn RAM.
  - Khi mạng phục hồi, NiFi tiếp tục đẩy tuần tự các giao dịch về trung tâm theo đúng thứ tự, không mất dù chỉ 1 bản ghi.

**Câu 19:** *(An/Ev)* Phản biện nhận định: "Apache NiFi là một công cụ xử lý dữ liệu lớn (ETL), vì vậy chúng ta nên sử dụng nó để thực hiện các phép toán phân tích dữ liệu phức tạp."
- **Trả lời:**
  - Phản đối nhận định. NiFi được thiết kế cho **Data Logistics (Vận chuyển & định tuyến dữ liệu)** — chuyên tập trung vào việc di chuyển, định tuyến và chuyển đổi nhẹ. NiFi **không được thiết kế** cho **Data Computation quy mô lớn** như Apache Spark hay Hadoop MapReduce. Nếu cố viết các luồng xử lý tính toán nặng (join nhiều bảng, tính toán thống kê hàng tỷ dòng) trực tiếp trong NiFi bằng Processor như JoltTransform hay ReplaceText, sẽ gây nghẽn bộ nhớ, nghẽn I/O và hiệu năng cực kỳ kém.

**Câu 20:** *(An/Ev)* Kết nối Apache NiFi để lấy dữ liệu từ các máy cảm biến IoT (tần suất gửi dữ liệu 100,000 sự kiện/giây). Phân tích các điểm nghẽn có thể xảy ra và đề xuất phương án mở rộng.
- **Trả lời:**
  - *Điểm nghẽn tiềm ẩn:* Ghi liên tục 100,000 events/giây sẽ làm nghẽn đĩa cứng I/O tại Content Repository và quá tải kết nối đơn lẻ của một node NiFi.
  - *Phương án mở rộng:*
    1. Triển khai cụm **NiFi Cluster** đa node được điều phối bởi Apache ZooKeeper — phân tán tải ra nhiều máy chủ.
    2. Sử dụng **MiNiFi (Mini NiFi)** gọn nhẹ cài đặt trực tiếp tại các Gateway biên (Edge) để gom cụm và nén dữ liệu trước khi gửi đến NiFi trung tâm.
    3. Đặt **Apache Kafka** làm tầng đệm trung gian phía trước NiFi để hấp thụ các đợt tải cực đại.
---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
- **Điểm đánh giá:** **10/10**
- **Nhận xét:** Bài làm thể hiện sự hiểu biết sâu sắc về mô hình Flow-Based Programming của Apache NiFi. Các bước thực hành, cấu hình Processors (`GenerateFlowFile`, `PutFile`), thiết lập cơ chế Back Pressure và Process Groups đều được mô tả chi tiết, rõ ràng và chuẩn xác.

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** *Khi thiết kế luồng dữ liệu NiFi nạp vào HDFS, nếu tần suất dữ liệu gửi đến rất cao nhưng kích thước mỗi FlowFile chỉ vài KB, làm thế nào để ngăn chặn hiện tượng 'Small Files Problem' gây quá tải cho NameNode của Hadoop?*
- **Trả lời:** *Chúng ta bắt buộc phải đặt Processor `MergeContent` ngay trước Processor `PutHDFS`. Trong `MergeContent`, ta thiết lập chiến lược gộp tệp (Merge Strategy = Bin-Packing Algorithm), cấu hình ngưỡng kích thước tối thiểu (Minimum Group Size = 128 MB) hoặc thời gian chờ tối đa (Max Bin Age = 5 phút). Khi đó, NiFi sẽ tự động gom hàng ngàn tệp tin siêu nhỏ thành một tệp tin lớn duy nhất trước khi ghi vào HDFS, giúp bảo vệ NameNode không bị cạn kiệt bộ nhớ RAM.*

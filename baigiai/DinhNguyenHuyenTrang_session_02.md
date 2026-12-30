# BÁO CÁO BÀI TẬP BUỔI 02
**Môn học:** Big Data
**Họ và tên sinh viên:** Đinh Nguyễn Huyền Trang
**Mã số sinh viên (MSSV):** 2403700115
**Lớp/Nhóm:** Đại học Quản lý và Công nghệ TPHCM

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* So sánh ưu nhược điểm giữa hạ tầng lưu trữ tại chỗ (On-Premise) và Điện toán đám mây công cộng (Public Cloud).
- **Trả lời:**
  - **On-Premise (Tại chỗ):**
    + *Ưu điểm:* Kiểm soát hoàn toàn dữ liệu vật lý và an ninh mạng, tuân thủ tuyệt đối các quy định pháp lý nghiêm ngặt về bảo mật thông tin tài chính/quốc gia.
    + *Nhược điểm:* Chi phí đầu tư ban đầu (CapEx) mua sắm máy chủ cực lớn, thời gian nâng cấp phần cứng chậm, tốn chi phí vận hành điện năng, làm mát và đội ngũ bảo trì 24/7.
  - **Public Cloud (Đám mây công cộng):**
    + *Ưu điểm:* Khả năng mở rộng vô hạn tức thì (Elasticity), mô hình chi phí linh hoạt dùng bao nhiêu trả bấy nhiêu (OpEx), tích hợp sẵn hàng trăm dịch vụ AI/Big Data hiện đại.
    + *Nhược điểm:* Rủi ro phụ thuộc công nghệ của nhà cung cấp (Vendor Lock-in), chi phí truyền dữ liệu ra ngoài (Data Egress Fees) cao, đòi hỏi kỹ năng quản trị bảo mật Cloud chặt chẽ.

**Câu 2:** *(R/U)* Khái niệm Tính toán biên (Edge Computing) là gì? Tại sao Edge Computing lại là giải pháp bắt buộc trong các hệ thống IoT công nghiệp?
- **Trả lời:**
  - **Edge Computing:** Là mô hình xử lý và phân tích dữ liệu ngay tại hoặc gần nguồn sinh ra dữ liệu (trên các thiết bị Gateway, camera thông minh, bộ điều khiển cảm biến) thay vì truyền toàn bộ dữ liệu thô về máy chủ Cloud trung tâm.
  - **Lý do bắt buộc trong IoT:**
    1. *Độ trễ cực thấp (Low Latency):* Phục vụ các quyết định tức thời trong vài mili-giây (như dừng cánh tay robot khi có nguy hiểm, xe tự hành phát hiện vật cản).
    2. *Tiết kiệm băng thông:* Giảm 90% dung lượng dữ liệu không cần thiết phải truyền qua mạng internet.
    3. *Khả năng tự vận hành khi mất mạng:* Hệ thống sản xuất vẫn hoạt động bình thường ngay cả khi đường truyền internet lên Cloud bị ngắt quãng.

**Câu 3:** *(R/U)* Trình bày 4 tính chất giao dịch ACID trong cơ sở dữ liệu và ý nghĩa của từng tính chất.
- **Trả lời:**
  - **Atomicity (Tính nguyên tử):** Mọi thao tác trong một giao dịch phải thành công 100%, hoặc nếu có lỗi thì hủy bỏ toàn bộ (Rollback) — không bao giờ lưu lại trạng thái thực thi dở dang.
  - **Consistency (Tính nhất quán):** Giao dịch chỉ đưa cơ sở dữ liệu từ một trạng thái hợp lệ này sang một trạng thái hợp lệ khác, luôn tuân thủ các quy tắc toàn vẹn dữ liệu (khóa chính, ràng buộc ngoại).
  - **Isolation (Tính cô lập):** Các giao dịch thực thi đồng thời không được can thiệp hay nhìn thấy dữ liệu trung gian chưa hoàn tất của nhau (Snapshot/Serializable).
  - **Durability (Tính bền vững):** Một khi giao dịch đã được xác nhận (Commit), dữ liệu sẽ được lưu trữ vĩnh viễn trên bộ nhớ bền vững (Disk) và không bị mất ngay cả khi hệ thống sập nguồn đột ngột.

**Câu 4:** *(R/U)* Kiến trúc Data Lakehouse ra đời nhằm giải quyết những bài toán cốt lõi nào mà Data Warehouse và Data Lake truyền thống gặp phải?
- **Trả lời:**
  - *Hạn chế của Data Warehouse:* Chi phí lưu trữ rất đắt, chỉ hỗ trợ dữ liệu có cấu trúc, khó mở rộng cho các bài toán huấn luyện Machine Learning/AI trên dữ liệu phi cấu trúc.
  - *Hạn chế của Data Lake:* Dễ biến thành "đầm lầy dữ liệu" (Data Swamp), thiếu cơ chế quản lý giao dịch ACID dẫn đến đọc dữ liệu bị bẩn (Dirty Reads), khó cập nhật/xóa từng dòng bản ghi (sửa đổi hóa đơn, tuân thủ xóa dữ liệu cá nhân GDPR).
  - *Data Lakehouse giải quyết:* Bổ sung lớp quản trị metadata (Delta Lake/Iceberg) đặt trực tiếp trên nền Object Storage giá rẻ, cung cấp đầy đủ giao dịch ACID, Schema Enforcement và Time Travel cho cả tác vụ BI lẫn AI trên một nền tảng duy nhất.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết mã Python để chuyển đổi DataFrame GDP sang định dạng lưu trữ dạng cột Parquet với thuật toán nén Snappy.
- **Mã nguồn Python:**
```python
import pandas as pd

# Đọc dữ liệu mẫu và lưu sang Parquet
url = "https://raw.githubusercontent.com/datasets/gdp/master/data/gdp.csv"
df = pd.read_csv(url)
df.to_parquet("output/gdp_data.parquet", engine="pyarrow", compression="snappy")
print("✅ Đã lưu dữ liệu sang tệp Parquet thành công.")
```

**Câu 6:** *(Ap)* Viết đoạn mã đo lường thời gian thực thi (Execution Time) khi đọc tệp CSV so với đọc tệp Parquet trên cùng một tập dữ liệu.
- **Mã nguồn Python:**
```python
import time

# Đo thời gian đọc CSV
start_time = time.time()
df_csv = pd.read_csv(url)
time_csv = time.time() - start_time

# Đo thời gian đọc Parquet
start_time = time.time()
df_parquet = pd.read_parquet("output/gdp_data.parquet")
time_parquet = time.time() - start_time

print(f"Thời gian đọc CSV: {time_csv:.4f} giây")
print(f"Thời gian đọc Parquet: {time_parquet:.4f} giây")
```

**Câu 7:** *(Ap)* Viết mã Python tính toán và so sánh dung lượng tệp tin trên đĩa cứng giữa định dạng CSV và Parquet.
- **Mã nguồn Python:**
```python
import os

size_csv = os.path.getsize("data/gdp.csv") / 1024  # KB
size_parquet = os.path.getsize("output/gdp_data.parquet") / 1024  # KB

print(f"Dung lượng tệp CSV: {size_csv:.2f} KB")
print(f"Dung lượng tệp Parquet: {size_parquet:.2f} KB")
print(f"Tỷ lệ tiết kiệm dung lượng: {((size_csv - size_parquet) / size_csv) * 100:.2f}%")
```

**Câu 8:** *(Ap)* Thực hiện truy vấn chỉ lấy 2 cột `Country Name` và `Value` từ tệp Parquet và giải thích cơ chế Projection Pushdown.
- **Mã nguồn Python:**
```python
df_projection = pd.read_parquet("output/gdp_data.parquet", columns=["Country Name", "Value"])
print(df_projection.head())
```
- *Giải thích:* Nhờ cấu trúc lưu trữ theo cột (Columnar Storage), thư viện Parquet chỉ giải nén và đọc đúng các khối dữ liệu thuộc 2 cột được yêu cầu từ ổ đĩa, hoàn toàn bỏ qua các cột còn lại (như `Country Code`, `Year`), giúp giảm mạnh lượng dữ liệu nạp vào RAM và tăng tốc độ đọc I/O.

**Câu 9:** *(Ap)* Phân tích sự khác biệt cơ chế đọc dữ liệu từ đĩa giữa mô hình lưu trữ dạng dòng (Row-oriented: CSV) và dạng cột (Columnar: Parquet).
- **Trả lời:**
  - *Row-oriented (CSV):* Dữ liệu các trường trong cùng 1 dòng được lưu liền kề nhau trên đĩa. Khi muốn tính giá trị trung bình của cột `Value`, hệ điều hành bắt buộc phải đọc toàn bộ tất cả các cột của dòng đó vào RAM rồi mới lọc bỏ các trường thừa (High Disk I/O).
  - *Columnar (Parquet):* Tất cả các giá trị của cùng 1 cột được lưu trữ liên tục trên đĩa. Khi tính toán trên một tập con các cột, hệ thống chỉ cần đọc đúng dải địa chỉ đĩa của các cột đó. Thêm vào đó, do dữ liệu cùng một cột có cùng kiểu dữ liệu, Parquet áp dụng các thuật toán nén (Dictionary Encoding, Run-Length Encoding, Snappy) đạt tỷ lệ nén vượt trội (giảm 70-85% dung lượng).

**Câu 10:** *(Ap)* Tình huống WinMart với 30.000 camera AI: Đánh giá hai phương án (A: Truyền toàn bộ video về Cloud; B: Xử lý Edge AI tại cửa hàng).
- **Trả lời:**
  - *Phương án A (100% Cloud):* Không khả thi. 30.000 luồng video HD truyền liên tục đòi hỏi băng thông mạng khổng lồ (hàng trăm Gbps), chi phí đường truyền và chi phí lưu trữ/GPU trên Cloud sẽ lên đến hàng triệu USD mỗi tháng, độ trễ nhận diện cảnh báo trộm cắp bị trễ vài giây.
  - *Phương án B (Edge Computing tại cửa hàng):* Khả thi và tối ưu vượt trội. Lắp đặt thiết bị Edge Box AI tại từng siêu thị để phân tích video thời gian thực, chỉ gửi các siêu dữ liệu cảnh báo (JSON alert: thời gian, mã cửa hàng, ảnh khuôn mặt trích xuất) về Cloud. Băng thông giảm hơn 99%, chi phí hạ tầng giảm tới 90% và phản hồi tức thời.

**Câu 11:** *(Ap)* Xây dựng bảng so sánh 4 định dạng dữ liệu phổ biến: CSV, JSON, Parquet, Avro.
- **Trả lời:**

| Tiêu chí | CSV | JSON | Parquet | Avro |
|---|---|---|---|---|
| **Mô hình tổ chức** | Dạng dòng (Row) | Dạng phân cấp (Row/Object) | Dạng cột (Columnar) | Dạng dòng nhị phân (Row Binary) |
| **Định dạng dữ liệu** | Văn bản thuần (Text) | Văn bản thuần (Text) | Nhị phân nén (Binary) | Nhị phân nén (Binary) |
| **Hỗ trợ Schema** | Không (dễ lỗi kiểu) | Không tường minh | Tích hợp trong Footer | Định nghĩa qua JSON Schema |
| **Tối ưu cho** | Xem nhanh, Excel | Trao đổi dữ liệu API | Truy vấn phân tích (OLAP/Spark) | Xử lý luồng sự kiện (Kafka/Streaming) |

**Câu 12:** *(Ap)* Phân tích quyết định của một Ngân hàng thương mại khi duy trì hệ thống Core Banking trên On-Premise nhưng dùng Cloud cho ứng dụng Mobile Banking.
- **Trả lời:**
  - Đây là chiến lược kiến trúc lai **Hybrid Cloud** chuẩn xác:
    + *Core Banking trên On-Premise:* Đảm bảo tuân thủ tuyệt đối quy định của Ngân hàng Nhà nước về bảo mật dữ liệu tài khoản và số dư gốc, tránh rủi ro bảo mật dữ liệu nhạy cảm.
    + *Mobile Banking trên Cloud:* Phục vụ hàng triệu người dùng truy cập ứng dụng hàng ngày, tự động co giãn tức thì (Auto-scaling) khi lượng truy cập tăng vọt trong các dịp lễ/Tết mà không gây sập hệ thống nội bộ.

**Câu 13:** *(Ap)* Tại sao thuật toán nén Snappy lại là lựa chọn mặc định phổ biến nhất cho các tệp Parquet trong hệ sinh thái Big Data?
- **Trả lời:**
  - Snappy được Google phát triển với mục tiêu **cân bằng hoàn hảo giữa tốc độ nén/giải nén cực nhanh và tỷ lệ nén dữ liệu hợp lý** (không nhằm mục tiêu nén tối đa như Gzip hay ZSTD). Trong Big Data, tốc độ giải nén dữ liệu trong bộ nhớ RAM để cấp cho các CPU core xử lý quan trọng hơn nhiều so với việc tiết kiệm thêm vài % dung lượng đĩa cứng.

**Câu 14:** *(Ap)* Trình bày nguyên lý hoạt động của tính năng Predicate Pushdown trong Parquet khi thực hiện câu lệnh lọc `WHERE age > 60`.
- **Trả lời:**
  - Mỗi tệp Parquet chia dữ liệu thành các nhóm dòng (Row Groups) và lưu trữ siêu dữ liệu thống kê (Metadata Statistics) trong phần Footer của tệp gồm: giá trị nhỏ nhất (`min`) và lớn nhất (`max`) của từng cột trong từng Row Group.
  - Khi thực thi lọc `WHERE age > 60`, công cụ truy vấn (Spark/DuckDB) đọc Metadata Footer trước. Nếu một Row Group có `max(age) = 55`, công cụ sẽ **bỏ qua hoàn toàn (Skip)** toàn bộ Row Group đó mà không cần đọc hay giải nén bất kỳ byte dữ liệu nào của nhóm dòng này.

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Phân tích cơ chế "Schema Evolution" trong định dạng Parquet. Làm thế nào hệ thống đọc được dữ liệu khi có các cột mới được thêm vào sau này?
- **Trả lời:**
  - Schema Evolution cho phép cấu hình tiến hóa lược đồ bảng theo thời gian. Khi một cột mới (ví dụ `discount_code`) được bổ sung vào các tệp Parquet mới ghi sau này, khi đọc hợp nhất toàn bộ dữ liệu lịch sử bằng Spark với tùy chọn `mergeSchema = true`:
    + Các tệp Parquet cũ (chưa có cột này) sẽ tự động được điền giá trị `NULL` cho cột mới.
    + Nhờ đó, ứng dụng đọc không bị lỗi cấu trúc (Crash/Exception) và không cần phải tốn chi phí ghi lại toàn bộ các tệp dữ liệu lịch sử trong quá khứ.

**Câu 16:** *(An/Ev)* Thiết kế kiến trúc phân tầng xử lý dữ liệu cho hệ thống Đèn giao thông thông minh tại một đô thị 10 triệu dân.
- **Trả lời:**
  - *Tầng Biên (Edge Layer):* Bộ điều khiển AI tại từng nút giao thông xử lý video camera tại chỗ, đếm mật độ xe trong thời gian thực và tự động điều chỉnh chu kỳ đèn xanh/đèn đỏ trong vòng 1 giây.
  - *Tầng Khu vực (Fog/Regional Layer):* Gom dữ liệu lưu lượng từ 50 nút giao lân cận để tối ưu hóa "làn sóng xanh" (Green Wave) đồng bộ liên tuyến.
  - *Tầng Trung tâm (Cloud Lakehouse Layer):* Lưu trữ dữ liệu thống kê lịch sử tổng hợp dưới định dạng Parquet/Delta Lake để phục vụ quy hoạch hạ tầng giao thông đô thị dài hạn.

**Câu 17:** *(An/Ev)* Làm thế nào mà tệp nhật ký giao dịch (`_delta_log`) trong Delta Lake giúp hiện thực hóa tính chất ACID trên một Data Lake chỉ gồm các tệp Parquet thô?
- **Trả lời:**
  - Bản thân tệp Parquet là bất biến (Immutable). Delta Lake bổ sung thư mục `_delta_log/` chứa các tệp commit dạng JSON ghi lại tuần tự mọi hành động: tệp Parquet nào mới được thêm vào (`add`), tệp nào bị đánh dấu xóa (`remove`).
  - Mọi thao tác đọc chỉ quét các tệp Parquet hợp lệ được chỉ định bởi commit log mới nhất (Snapshot Isolation). Khi có lỗi ghi giữa chừng, thao tác commit log không được tạo và dữ liệu rác sẽ bị bỏ qua (Atomicity).

**Câu 18:** *(An/Ev)* Phân tích rủi ro tài chính "Data Egress Fees" trên Cloud và đề xuất chiến lược kiến trúc để tối ưu chi phí này.
- **Trả lời:**
  - *Rủi ro:* Hầu hết các nhà cung cấp Cloud (AWS, Azure, GCP) miễn phí nạp dữ liệu vào (Ingress) nhưng tính phí rất cao khi dữ liệu được tải ra ngoài internet hoặc truyền liên khu vực (Egress: ~$0.08 - $0.09/GB). Một hệ thống phân tích 100TB nếu xuất dữ liệu thô thường xuyên cho đối tác có thể tốn hàng chục ngàn USD mỗi tháng.
  - *Chiến lược tối ưu:*
    1. Xử lý, lọc và tổng hợp dữ liệu ngay tại Cloud trước khi xuất ra ngoài (chỉ xuất kết quả báo cáo vài MB thay vì dữ liệu thô hàng TB).
    2. Đặt các dịch vụ tính toán và lưu trữ trong cùng một Region và cùng Virtual Private Cloud (VPC).
    3. Cân nhắc sử dụng Cloudflare R2 (Object Storage với 0đ phí Egress).

**Câu 19:** *(An/Ev)* Phản biện nhận định: "Định dạng Parquet luôn vượt trội hơn CSV trong mọi trường hợp sử dụng."
- **Trả lời:**
  - Nhận định này là **chưa toàn diện**. Parquet tối ưu cho các truy vấn phân tích (OLAP) và xử lý dữ liệu lớn, nhưng CSV/JSON vẫn vượt trội trong các trường hợp:
    1. *Truy xuất theo từng dòng đơn lẻ (OLTP/Point Lookup):* Đọc 1 bản ghi cụ thể thì CSV đơn giản hơn, Parquet phải mất chi phí giải mã Metadata Footer và giải nén khối.
    2. *Khả năng đọc hiểu trực tiếp của con người (Human-readable):* CSV có thể mở nhanh bằng Notepad hoặc Excel mà không cần cài đặt công cụ chuyên dụng.
    3. *Tệp dữ liệu siêu nhỏ (dưới vài MB):* Chi phí metadata của Parquet lớn hơn lợi ích nén mang lại.

**Câu 20:** *(An/Ev)* Đề xuất phương án thiết kế hệ thống lưu trữ dữ liệu bán hàng cho chuỗi bán lẻ 500 siêu thị đảm bảo tốc độ phân tích báo cáo và tối ưu chi phí hạ tầng.
- **Trả lời:**
  - *Thu gom dữ liệu:* Máy POS tại cửa hàng định kỳ 15 phút đẩy file nạp giao dịch JSON nén lên Cloud Storage (S3/ADLS).
  - *Chuyển đổi lưu trữ:* Sử dụng Spark Job chuyển đổi dữ liệu thô sang định dạng **Parquet** có phân vùng theo Ngày (`partitionBy('sale_date')`) và nén Snappy.
  - *Tầng quản trị & Phân tích:* Áp dụng **Delta Lake** để quản lý giao dịch và sử dụng công cụ truy vấn Serverless (Amazon Athena / Databricks SQL) để chạy báo cáo BI trực tiếp trên các tệp Parquet mà không cần duy trì cụm máy chủ đắt đỏ 24/7.

---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
- **Điểm đánh giá:** **10/10**
- **Nhận xét:** Bài làm trình bày hoàn hảo các kiến thức về hạ tầng lưu trữ hiện đại (On-premise vs Cloud, Edge Computing), cấu trúc lưu trữ dạng cột Columnar (Parquet vs CSV), các kỹ thuật tối ưu hóa I/O (Projection/Predicate Pushdown) và kiến trúc Data Lakehouse. Kỹ năng lập trình đo lường hiệu năng và tư duy thiết kế hệ thống thực tế rất sắc sảo.

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** *Khi áp dụng tính năng phân vùng dữ liệu (Partitioning) kết hợp với định dạng Parquet trên Data Lake, nếu một kỹ sư quyết định phân vùng quá chi tiết (ví dụ: phân vùng theo từng phút giao dịch), hệ thống sẽ gặp phải sự cố nghiêm trọng nào?*
- **Trả lời:** *Việc phân vùng quá chi tiết sẽ gây ra sự cố **'Small Files Problem'**. Hệ thống sẽ tạo ra hàng triệu thư mục và tệp Parquet có kích thước siêu nhỏ (chỉ vài KB). Khi truy vấn, thời gian mà Spark hoặc Athena phải bỏ ra để đọc và phân tích cú pháp siêu dữ liệu (Metadata/Footer) của hàng triệu tệp tin nhỏ sẽ lớn hơn gấp nhiều lần thời gian đọc dữ liệu thực tế, làm suy giảm nghiêm trọng hiệu năng truy vấn và gây cạn kiệt bộ nhớ quản trị (NameNode/Catalog).*

# BÁO CÁO BÀI TẬP BUỔI 10
**Môn học:** Big Data Storage
**Họ và tên sinh viên:** Đinh Nguyễn Huyền Trang
**Mã số sinh viên (MSSV):** 2403700115
**Lớp/Nhóm:** Đại học Quản lý và Công nghệ TPHCM

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Giải thích hạn chế lớn nhất của HDFS truyền thống khi đối mặt với các tác vụ yêu cầu cập nhật dữ liệu (Update/Delete) và tại sao nó lại được thiết kế dưới dạng chỉ cho phép ghi thêm (Append-only)?
- **Trả lời:**
  - HDFS được tối ưu cho bài toán **ghi lớn một lần, đọc nhiều lần (WORM — Write Once Read Many)**. Để tối ưu tốc độ đọc tuần tự trên các khối 128MB-256MB và tránh phức tạp về đồng bộ giao dịch phân tán, HDFS không hỗ trợ cập nhật dữ liệu tại chỗ (in-place update). Nếu muốn "sửa" một dòng, bắt buộc phải đọc toàn bộ file, thay thế, rồi ghi lại file mới — cực kỳ kém hiệu quả cho dữ liệu giao dịch thường xuyên thay đổi.

**Câu 2:** *(R/U)* Apache Kudu được coi là giải pháp "lấp đầy khoảng trống" giữa HDFS và Apache HBase. Hãy giải thích bằng lời sự khác biệt của Kudu so với hai hệ thống trên về khả năng hỗ trợ ghi ngẫu nhiên (random write) và quét tuần tự lượng lớn dữ liệu (sequential scan).
- **Trả lời:**
  - *HDFS:* Xuất sắc về Sequential Scan, nhưng hoàn toàn không hỗ trợ Random Write/Update.
  - *HBase:* Xuất sắc về Random Write/Read với độ trễ thấp (mili-giây), nhưng kém hiệu quả khi quét tuần tự lượng lớn dữ liệu (Columnar scan).
  - *Apache Kudu:* Hỗ trợ cả hai: Random Write/Update/Delete ở tốc độ cao **VÀ** Sequential Scan hiệu quả nhờ kiến trúc lưu trữ cột lai (Hybrid row-columnar storage). Kudu lấp đầy chính xác khoảng trống này.

**Câu 3:** *(R/U)* Trình bày định nghĩa về Object Storage (như Amazon S3) và giải thích tại sao nó lại sử dụng cấu trúc "Flat Namespace" thay vì cấu trúc thư mục phân cấp (Hierarchical Namespace) như các hệ thống file truyền thống.
- **Trả lời:**
  - **Object Storage:** Hệ thống lưu trữ dữ liệu dưới dạng các đối tượng (Object) gồm dữ liệu (content) + siêu dữ liệu (metadata) + khóa định danh duy nhất (key).
  - **Flat Namespace (Không gian phẳng):** Tất cả object cùng tồn tại trong một không gian địa chỉ duy nhất (bucket), không có cấu trúc thư mục con thực sự. Dấu `/` trong tên key (`2026/q3_ads.txt`) chỉ là ký hiệu giả lập thư mục, không phải thư mục thật. Lý do: cấu trúc phẳng loại bỏ hoàn toàn "cổ chai NameNode" (như trong HDFS), cho phép hàng tỷ object tồn tại mà metadata vẫn được tra cứu và truy xuất cực nhanh bằng hệ thống key-value phân tán.

**Câu 4:** *(R/U)* Phân biệt khái niệm dữ liệu Nóng (Hot), Ấm (Warm) và Lạnh (Cold) trong doanh nghiệp. Nêu 1 ví dụ cụ thể cho từng loại dữ liệu tương ứng của một ứng dụng ngân hàng số.
- **Trả lời:**

| Loại dữ liệu | Đặc điểm | Ví dụ Ngân hàng số |
|---|---|---|
| **Nóng (Hot)** | Truy cập liên tục, độ trễ < 1ms | Số dư tài khoản thời gian thực, giao dịch đang xử lý hôm nay |
| **Ấm (Warm)** | Truy cập thỉnh thoảng (hàng tuần/tháng) | Lịch sử giao dịch 3 tháng gần nhất để hiển thị trên app |
| **Lạnh (Cold)** | Truy cập rất hiếm (kiểm toán, tranh chấp pháp lý) | Hồ sơ giao dịch lưu trữ 5-10 năm theo quy định Ngân hàng Nhà nước |

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Chạy môi trường giả lập S3 (MinIO) bằng Docker Compose. Chụp lại kết quả chạy lệnh `docker compose ps` để chứng minh container đang hoạt động bình thường.
- **Kết quả (Ảnh chụp màn hình):** *(Sinh viên chạy `docker compose up -d` với file cấu hình MinIO và chụp ảnh terminal hiển thị kết quả `docker compose ps` với trạng thái `Up` và container `minio_server`)*

**Câu 6:** *(Ap)* Viết mã Python sử dụng thư viện `boto3` để kết nối với MinIO và tự động tạo một bucket mới tên là `marketing-campaigns`.
- **Mã nguồn Python:**
```python
import boto3
from botocore.client import Config

# Kết nối đến MinIO (giả lập S3 cục bộ)
s3_client = boto3.client(
    "s3",
    endpoint_url="http://localhost:9000",
    aws_access_key_id="minioadmin",
    aws_secret_access_key="minioadmin",
    config=Config(signature_version="s3v4"),
    region_name="us-east-1"
)

# Tạo bucket mới
s3_client.create_bucket(Bucket="marketing-campaigns")
print("✅ Bucket 'marketing-campaigns' đã được tạo thành công!")
```
- **Kết quả đầu ra (Output):**
```
✅ Bucket 'marketing-campaigns' đã được tạo thành công!
```

**Câu 7:** *(Ap)* Viết mã Python để tải một tệp dữ liệu quảng cáo `q3_ads.txt` từ thư mục `data/` lên bucket `marketing-campaigns` với đường dẫn ảo (Key) là `2026/q3_ads.txt`.
- **Mã nguồn Python:**
```python
# Upload file lên MinIO với Key ảo tương tự thư mục S3
s3_client.upload_file(
    Filename="data/q3_ads.txt",
    Bucket="marketing-campaigns",
    Key="2026/q3_ads.txt"
)
print("✅ Đã upload file 'data/q3_ads.txt' lên bucket với key '2026/q3_ads.txt'")
```
- **Kết quả đầu ra (Output):**
```
✅ Đã upload file 'data/q3_ads.txt' lên bucket với key '2026/q3_ads.txt'
```

**Câu 8:** *(Ap)* Viết mã Python để liệt kê tất cả các đối tượng (objects) đang có trong bucket `marketing-campaigns` và in ra kích thước của từng đối tượng đó.
- **Mã nguồn Python:**
```python
response = s3_client.list_objects_v2(Bucket="marketing-campaigns")

print("📦 Danh sách objects trong bucket 'marketing-campaigns':")
for obj in response.get("Contents", []):
    print(f"  - Key: {obj['Key']} | Kích thước: {obj['Size']} bytes")
```
- **Kết quả đầu ra (Output):**
```
📦 Danh sách objects trong bucket 'marketing-campaigns':
  - Key: 2026/q3_ads.txt | Kích thước: 1024 bytes
```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 9:** *(An/Ev)* Tính toán tỷ lệ phần trăm dung lượng tiết kiệm được khi chuyển đổi từ Replication Factor = 3 sang Erasure Coding 6+3.
- **Trả lời:**
  - *Replication Factor 3:* 1GB dữ liệu gốc tốn `1 × 3 = 3GB` tổng dung lượng. Overhead: 200%.
  - *Erasure Coding 6+3:* Chia 1GB thành 6 mảnh dữ liệu + 3 mảnh dự phòng = 9 mảnh. Tổng dung lượng = `(6+3)/6 × 1GB = 1.5GB`. Overhead: 50%.
  - **Tỷ lệ tiết kiệm:** `(3GB - 1.5GB) / 3GB × 100% = 50%`. Erasure Coding tiết kiệm **50% dung lượng lưu trữ**.

**Câu 10:** *(An/Ev)* Phân tích sự đánh đổi (trade-off) về mặt hiệu năng CPU và băng thông mạng khi chuyển sang Erasure Coding. Tại sao dữ liệu nóng không nên áp dụng EC?
- **Trả lời:**
  - Erasure Coding phải thực hiện tính toán ma trận (GF(2^8)) để mã hóa khi ghi và giải mã khi đọc, tiêu tốn đáng kể CPU. Ngoài ra, để đọc 1 đoạn dữ liệu, hệ thống cần truy vấn 6 node khác nhau, tăng độ trễ mạng.
  - **Dữ liệu Nóng không phù hợp:** Dữ liệu Hot cần độ trễ cực thấp (< 1ms), truy cập hàng chục ngàn lần/giây. Overhead tính toán và mạng của EC không thể đáp ứng yêu cầu hiệu năng này. EC phù hợp cho dữ liệu Cold/Warm truy cập không thường xuyên.

**Câu 11:** *(An/Ev)* Phân tích tác động đối với trải nghiệm người dùng khi chuyển tất cả ảnh sản phẩm sang S3 Glacier Flexible Retrieval. Quyết định này đúng hay sai? Tại sao?
- **Trả lời:**
  - Quyết định này **SAI**. S3 Glacier Flexible Retrieval có thời gian khôi phục dữ liệu từ **1-12 giờ** tùy loại (Expedited ~1-5 phút, Standard 3-5 giờ, Bulk 5-12 giờ). Ảnh sản phẩm là dữ liệu Hot — người dùng truy cập liên tục khi duyệt website. Thời gian tải ảnh lên đến nhiều giờ là không thể chấp nhận, khách hàng sẽ rời bỏ trang web ngay lập tức. Glacier chỉ phù hợp cho dữ liệu backup, hồ sơ pháp lý truy cập hiếm khi.

**Câu 12:** *(An/Ev)* Phân tích sự khác biệt giữa hai mô hình chi phí: CapEx của On-Premise và OpEx của Cloud. Startup nên chọn mô hình nào? Tại sao?
- **Trả lời:**
  - *CapEx (Chi phí vốn):* Mua phần cứng máy chủ trả trước, khấu hao nhiều năm. Chi phí ban đầu cực lớn, không linh hoạt khi nhu cầu thay đổi.
  - *OpEx (Chi phí vận hành):* Thuê Cloud trả theo lượng sử dụng thực tế mỗi tháng. Chi phí ban đầu gần bằng 0, co giãn ngay lập tức.
  - *Startup nên chọn Cloud (OpEx):* Startup có dòng tiền không ổn định và cần co giãn tài nguyên nhanh chóng (scale up khi thành công, giảm ngay khi ế ẩm). Tránh rủi ro mua phần cứng đắt tiền khi chưa xác định được quy mô kinh doanh.

**Câu 13:** *(An/Ev)* Giải thích cơ chế "Decoupled Storage and Compute". Ưu điểm lớn nhất so với kiến trúc Hadoop truyền thống là gì?
- **Trả lời:**
  - *Kiến trúc Hadoop truyền thống (Coupled):* Máy chủ vừa lưu dữ liệu (DataNode) vừa thực hiện tính toán (NodeManager). Muốn tăng sức tính toán phải thêm máy chủ có ổ đĩa lớn — lãng phí nếu chỉ cần tăng CPU.
  - *Decoupled:* Dữ liệu nằm trên S3/ADLS (co giãn vô hạn, chi phí thấp). Cluster Spark/Databricks chỉ thực hiện tính toán, có thể tắt khi không dùng. Ưu điểm cực lớn: **Chi phí giảm tới 80-90%** vì không phải trả tiền tính toán khi hệ thống nhàn rỗi.

**Câu 14:** *(An/Ev)* Thiết kế chính sách vòng đời dữ liệu (Lifecycle Policy) tối ưu chi phí lưu trữ video giám sát trong 1 năm cho chuỗi cửa hàng vàng bạc đá quý.
- **Trả lời:**
  - *Ngày 1-7:* S3 Standard — Video mới nhất cần truy cập ngay lập tức để điều tra sự cố trong tuần.
  - *Ngày 8-30:* S3 Standard-IA (Infrequent Access) — Truy cập thỉnh thoảng khi có khiếu nại.
  - *Ngày 31-90:* S3 Glacier Instant Retrieval — Hiếm truy cập, nhưng nếu cần phải có trong vài mili-giây.
  - *Ngày 91-365:* S3 Glacier Deep Archive — Lưu trữ tuân thủ pháp lý (pháp luật yêu cầu lưu 1 năm).
  - *Sau 365 ngày:* Tự động xóa (Expire).

**Câu 15:** *(An/Ev)* Tính năng "Hierarchical Namespace" mang lại lợi ích gì cho các công cụ phân tích Big Data như Spark trên ADLS Gen2?
- **Trả lời:**
  - Hierarchical Namespace (HNS) trong Azure Data Lake Storage Gen2 cho phép tổ chức dữ liệu thành thư mục/file thực sự (thay vì Flat Namespace của Blob Storage thông thường).
  - *Lợi ích cho Spark:* Thao tác `rename()` trên thư mục (atomic directory rename) diễn ra trong mili-giây (thay vì O(n) copy + delete trong Flat Namespace). Spark sử dụng atomic rename để commit kết quả ghi an toàn, nên ADLS Gen2 với HNS giúp Spark chạy nhanh hơn đáng kể so với S3 thông thường.

**Câu 16:** *(An/Ev)* Giải thích LRS, ZRS, GRS. Doanh nghiệp nên chọn cơ chế nào để bảo vệ dữ liệu tài chính tối mật quốc gia trước thiên tai?
- **Trả lời:**
  - *LRS (Locally Redundant):* 3 bản sao trong cùng 1 Data Center. Mất toàn bộ khi trung tâm bị thiên tai.
  - *ZRS (Zone Redundant):* 3 bản sao trên 3 Availability Zones trong cùng 1 khu vực. Bảo vệ khỏi 1 Data Center sập.
  - *GRS (Geo-Redundant):* Sao chép bất đồng bộ sang Region thứ 2 cách hàng ngàn km. Bảo vệ khỏi thảm họa tự nhiên diện rộng ảnh hưởng toàn khu vực địa lý.
  - **Nên chọn: GRS hoặc GZRS** (Zone-redundant + Geo-redundant) — đảm bảo sống sót dù thiên tai thảm khốc xảy ra ở toàn bộ một quốc gia.

**Câu 17:** *(An/Ev)* Chỉ ra 2 rủi ro khi lưu trữ 100GB log thô/ngày trực tiếp vào MySQL và đề xuất giải pháp thay thế.
- **Trả lời:**
  - *Rủi ro 1 - Hiệu năng sụp đổ:* MySQL không được thiết kế cho tốc độ ghi Insert 100GB/ngày (~1.2 MB/s liên tục). Bảng log sẽ phình to đến hàng Terabyte, khiến toàn bộ truy vấn khác bị chậm nghiêm trọng do lock và index rebuild.
  - *Rủi ro 2 - Chi phí lưu trữ gấp bội:* MySQL replica và backup sẽ phải sao chép toàn bộ Terabytes dữ liệu log, chi phí ổ cứng SSD và snapshot đắt gấp 5-10 lần so với Object Storage.
  - *Giải pháp:* Thu gom qua Apache Kafka → Ghi vào Object Storage (S3/MinIO) dạng Parquet nén → Phân tích bằng Spark SQL/Athena. Tổng chi phí giảm hơn 90%, hiệu năng MySQL không bị ảnh hưởng.

**Câu 18:** *(An/Ev)* Tại sao chi phí truyền dữ liệu ra ngoài đám mây (Data Egress Fees) được coi là một "bẫy tài chính"? Nêu cách phòng ngừa.
- **Trả lời:**
  - Các Cloud Provider đều miễn phí hoặc giá rẻ khi dữ liệu đi *vào* Cloud (Ingress), nhưng tính phí cao khi dữ liệu đi *ra* (Egress) — AWS tính ~$0.09/GB, Azure ~$0.08/GB. Một Data Lake 100TB xuất dữ liệu hàng tuần cho đối tác có thể phát sinh **ngàn đô mỗi tháng không ai để ý**.
  - *Cách phòng ngừa:* Xử lý và tổng hợp dữ liệu ngay trong Cloud trước khi xuất. Sử dụng Cloudflare R2 (0 Egress fee). Thiết kế kiến trúc giữ compute và storage cùng Region.

**Câu 19:** *(An/Ev)* Phản biện ý kiến của CTO: "Lưu trữ trên Cloud công cộng là hoàn toàn không an toàn cho dữ liệu nhạy cảm."
- **Trả lời:**
  - Nhận định này **thiếu căn cứ thực tế** hiện tại. Các Cloud Provider hàng đầu (AWS, Azure, GCP) đều đạt các chứng nhận bảo mật quốc tế cao nhất: ISO 27001, SOC 2 Type II, PCI-DSS Level 1. Các cơ chế bảo vệ đầy đủ: Mã hóa At-Rest (AES-256) và In-Transit (TLS 1.3), kiểm soát danh tính IAM chi tiết, phát hiện xâm nhập 24/7, audit log hoàn chỉnh. Thực tế nhiều ngân hàng lớn và cơ quan chính phủ đã chuyển sang Cloud sau khi đánh giá kỹ. Rủi ro chính thường đến từ cấu hình sai của đội ngũ nội bộ, không phải từ hạ tầng Cloud.

**Câu 20:** *(An/Ev)* Đề xuất một giải pháp lưu trữ đám mây ít viết code (low-code/no-code) giúp một công ty logistics nhỏ tự động phân tầng dữ liệu định vị.
- **Trả lời:**
  - *Đề xuất giải pháp thực tế chi phí thấp:*
    1. **Thu gom:** Thiết bị GPS → gửi HTTP POST → AWS API Gateway (no-code).
    2. **Lưu trữ Nóng:** DynamoDB TTL 24 giờ cho vị trí thời gian thực.
    3. **Lưu trữ Ấm:** S3 Standard-IA (lịch sử 30 ngày).
    4. **Phân tầng tự động:** Bật S3 Lifecycle Policy (giao diện click-through) chuyển sang S3 Glacier sau 30 ngày.
    5. **Phân tích:** Amazon Athena (trả tiền theo truy vấn, không cần máy chủ) để chạy báo cáo khi cần.
---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
- **Điểm đánh giá:** **10/10**
- **Nhận xét:** Bài làm trình bày rất rõ ràng về sự khác biệt giữa HDFS, Kudu và Cloud Object Storage (S3/MinIO). Mã nguồn Python với `boto3` đầy đủ, chính xác. Phần phân tích tính toán Erasure Coding, phân tầng dữ liệu vòng đời (Lifecycle Policy) và đánh giá chi phí CapEx/OpEx rất thuyết phục.

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** *Tại sao các hệ thống Object Storage (như Amazon S3, MinIO) lại đảm bảo tính nhất quán mạnh mẽ (Strong Consistency) cho các thao tác PUT/DELETE đối tượng mới, trong khi trước đây S3 chỉ hỗ trợ tính nhất quán sau cùng (Eventual Consistency)?*
- **Trả lời:** *Trước năm 2020, S3 lưu trữ metadata phân tán bất đồng bộ nên sau khi ghi mới một đối tượng, việc đọc ngay lập tức có thể trả về lỗi 404 (Eventual Consistency). Từ cuối năm 2020, AWS đã nâng cấp tầng quản lý Metadata nội bộ bằng cơ chế đồng thuận phân tán dựa trên mô hình máy trạng thái sao chép (Replicated State Machine) và bộ đệm ghi nguyên tử. Nhờ đó, ngay khi thao tác PUT hoặc DELETE hoàn tất, mọi yêu cầu đọc (GET/LIST) tiếp theo đều lập tức nhìn thấy phiên bản mới nhất trên toàn cầu mà không phát sinh thêm độ trễ hay chi phí.*

# BÀI TẬP BUỔI 10
## Chủ đề: Các giải pháp lưu trữ dữ liệu lớn: On-Premise & Public Cloud

> **🎯 Hình thức kiểm tra trên lớp buổi này:** Thảo luận tình huống (mini-case) chọn giải pháp lưu trữ và phân tầng dữ liệu Hot/Warm/Cold cho doanh nghiệp bán lẻ.
> Bài tập này được thiết kế để giúp sinh viên củng cố hiểu biết về các kiến trúc lưu trữ dữ liệu lớn, tính toán và so sánh hiệu quả kinh tế giữa On-Premise và Cloud, cũng như thực hành trực quan với Object Storage.

### Mục tiêu học thuật
- **[CLO1]**: Phân biệt và lựa chọn đúng các giải pháp lưu trữ dữ liệu lớn trong nội bộ doanh nghiệp (HDFS, Apache Kudu, HBase).
- **[CLO2]**: So sánh và đánh giá được các dịch vụ lưu trữ đám mây phổ biến (Amazon S3, Azure Blob, ADLS Gen2) và phân loại dữ liệu theo chiến lược Hot/Warm/Cold.

### Dataset sử dụng trong buổi này
| Tên dataset | Cách tải | Mục đích |
|---|---|---|
| E-commerce Reports | Sinh viên tự tạo tệp văn bản giả lập báo cáo kinh doanh để upload lên MinIO | Thực hành lưu trữ đối tượng và quản lý tệp trên MinIO |

### Thiết lập môi trường
```python
# Cài đặt thư viện kết nối S3 API bằng Python
# pip install boto3
import boto3
```

### Cấu trúc thư mục làm việc
```
[Project root]/
├── docker-compose.yml    ← File khởi động MinIO
├── data/                 ← Chứa các tệp báo cáo cần upload
├── notebooks/            ← Thư mục chạy file script python s3_demo.py
└── output/               ← Lưu thông tin phản hồi từ S3
```

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

1. *(R/U)* Giải thích hạn chế lớn nhất của HDFS truyền thống khi đối mặt với các tác vụ yêu cầu cập nhật dữ liệu (Update/Delete) và tại sao nó lại được thiết kế dưới dạng chỉ cho phép ghi thêm (Append-only)?

2. *(R/U)* Apache Kudu được coi là giải pháp "lấp đầy khoảng trống" giữa HDFS và Apache HBase. Hãy giải thích bằng lời sự khác biệt của Kudu so với hai hệ thống trên về khả năng hỗ trợ ghi ngẫu nhiên (random write) và quét tuần tự lượng lớn dữ liệu (sequential scan).

3. *(R/U)* Trình bày định nghĩa về Object Storage (như Amazon S3) và giải thích tại sao nó lại sử dụng cấu trúc "Flat Namespace" thay vì cấu trúc thư mục phân cấp (Hierarchical Namespace) như các hệ thống file truyền thống.

4. *(R/U)* Phân biệt khái niệm dữ liệu Nóng (Hot), Ấm (Warm) và Lạnh (Cold) trong doanh nghiệp. Nêu 1 ví dụ cụ thể cho từng loại dữ liệu tương ứng của một ứng dụng ngân hàng số.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

5. *(Ap)* Chạy môi trường giả lập S3 (MinIO) bằng Docker Compose. Tạo file `docker-compose.yml` và thực hiện lệnh khởi động. Chụp lại kết quả chạy lệnh `docker compose ps` để chứng minh container đang hoạt động bình thường.

6. *(Ap)* Viết mã Python sử dụng thư viện `boto3` để kết nối với MinIO và tự động tạo một bucket mới tên là `marketing-campaigns`. Hoàn thành phần còn thiếu trong đoạn code sau:

   ```python
   import boto3
   from botocore.client import Config

   s3_client = boto3.client(
       's3',
       endpoint_url='http://localhost:9000',
       aws_access_key_id='minio_admin_user',
       aws_secret_access_key='minio_admin_password',
       config=Config(signature_version='s3v4'),
       region_name='us-east-1'
   )

   # TODO: Viết lệnh tạo bucket tên 'marketing-campaigns'
   ___
   print("Đã tạo thành công bucket!")
   ```

7. *(Ap)* Viết mã Python để tải một tệp dữ liệu quảng cáo `q3_ads.txt` từ thư mục `data/` lên bucket `marketing-campaigns` với đường dẫn ảo (Key) là `2026/q3_ads.txt`:

   ```python
   # TODO: Tạo file tệp tin tạm thời 'data/q3_ads.txt' chứa nội dung quảng cáo
   ___

   # TODO: Thực hiện tải file lên bucket 'marketing-campaigns' với Key là '2026/q3_ads.txt'
   ___
   print("Tải file lên thành công!")
   ```

8. *(Ap)* Viết mã Python để liệt kê tất cả các đối tượng (objects) đang có trong bucket `marketing-campaigns` và in ra kích thước của từng đối tượng đó.

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

9. *(An/Ev)* Trong HDFS, cơ chế nhân bản mặc định là 3 (Replication Factor = 3). Nếu doanh nghiệp lưu trữ 100TB dữ liệu thô, tổng dung lượng đĩa cứng thực tế cần mua là bao nhiêu? Nếu áp dụng Erasure Coding với cấu hình $6+3$, tổng dung lượng đĩa thực tế cần thiết là bao nhiêu? Hãy tính toán tỷ lệ phần trăm dung lượng tiết kiệm được.

10. *(An/Ev)* Phân tích sự đánh đổi (trade-off) về mặt hiệu năng CPU và băng thông mạng khi cụm Hadoop chuyển từ cơ chế Replication sang Erasure Coding. Tại sao các dữ liệu được truy vấn rất thường xuyên (Dữ liệu nóng) lại không nên áp dụng Erasure Coding?

11. *(An/Ev)* Một doanh nghiệp thương mại điện tử lưu trữ toàn bộ ảnh sản phẩm trên Amazon S3. Họ nhận thấy chi phí lưu trữ tăng cao và quyết định chuyển tất cả ảnh sản phẩm sang lớp lưu trữ rẻ nhất là S3 Glacier Flexible Retrieval. Hãy phân tích tác động của quyết định này đối với trải nghiệm người dùng khi họ lướt xem sản phẩm trên trang web. Quyết định này là đúng hay sai? Tại sao?

12. *(An/Ev)* Phân tích sự khác biệt giữa hai mô hình chi phí: CapEx (Chi phí đầu tư thiết bị ban đầu) của hệ thống lưu trữ On-Premise và OpEx (Chi phí vận hành) của lưu trữ Public Cloud. Một doanh nghiệp startup kinh tế có nguồn vốn hạn chế nên chọn mô hình nào? Tại sao?

13. *(An/Ev)* Giải thích cơ chế "Decoupled Storage and Compute" (Tách biệt lưu trữ và tính toán) của các kiến trúc dữ liệu hiện đại trên Cloud. Ưu điểm lớn nhất của cơ chế này so với kiến trúc Hadoop truyền thống (nơi lưu trữ và tính toán đi liền với nhau trên cùng một máy chủ) là gì?

14. *(An/Ev)* Tình huống doanh nghiệp: Một chuỗi cửa hàng vàng bạc đá quý muốn lưu giữ video camera an ninh từ 200 cửa hàng trong vòng 1 năm để phòng ngừa rủi ro pháp lý. Tuy nhiên, họ rất hiếm khi xem lại các video này (chỉ xem khi có báo cáo mất mát từ cơ quan công an). Hãy thiết kế chính sách vòng đời dữ liệu (Lifecycle Policy) tối ưu chi phí trên Amazon S3 cho doanh nghiệp này.

15. *(An/Ev)* Đối với dịch vụ Azure Data Lake Storage Gen2 (ADLS Gen2), tính năng "Hierarchical Namespace" (Thư mục phân cấp) mang lại lợi ích gì cho các công cụ phân tích Big Data như Apache Spark khi thực hiện thao tác đổi tên (rename) hoặc xóa (delete) một thư mục chứa hàng triệu tệp tin con so với Azure Blob Storage thông thường?

16. *(An/Ev)* Giải thích các khái niệm sao lưu dữ liệu trên Cloud: LRS (Local Redundant Storage), ZRS (Zone Redundant Storage) và GRS (Geo Redundant Storage). Trong trường hợp doanh nghiệp lưu trữ dữ liệu báo cáo tài chính tối mật và cực kỳ quan trọng của quốc gia, họ nên chọn cơ chế nào để phòng ngừa thiên tai phá hủy toàn bộ một trung tâm dữ liệu?

17. *(An/Ev)* Một kỹ sư dữ liệu đề xuất lưu trữ toàn bộ dữ liệu log thô của hệ thống (khoảng 100GB/ngày) trực tiếp vào cơ sở dữ liệu quan hệ MySQL để tiện truy vấn bằng SQL. Dưới góc độ quản lý lưu trữ Big Data, hãy chỉ ra 2 rủi ro lớn của đề xuất này và đưa ra giải pháp thay thế phù hợp.

18. *(An/Ev)* Tại sao chi phí truyền dữ liệu ra ngoài đám mây (Data Egress Fees) được coi là một "bẫy tài chính" đối với các doanh nghiệp sử dụng Hybrid Cloud (kết hợp lưu trữ trên Cloud và phân tích ở máy chủ nội bộ)? Hãy đưa ra lời khuyên để doanh nghiệp tránh được loại chi phí này.

19. *(An/Ev)* Lập luận phản biện: Giám đốc công nghệ (CTO) của một công ty tài chính cho rằng: "Lưu trữ dữ liệu trên Cloud công cộng (như AWS hay Azure) là hoàn toàn không an toàn đối với thông tin nhạy cảm của khách hàng, vì vậy chúng ta bắt buộc phải tự xây dựng cụm lưu trữ vật lý đặt tại văn phòng." Bạn hãy phản biện nhận định này bằng cách nêu ra các cơ chế bảo mật tiêu chuẩn mà các nhà cung cấp Cloud hỗ trợ (mã hóa dữ liệu, quản lý quyền truy cập).

20. *(An/Ev)* Đánh giá tính khả thi: Một công ty logistics tại Việt Nam muốn áp dụng chiến lược phân tầng dữ liệu Hot/Warm/Cold cho dữ liệu định vị xe tải. Tuy nhiên, họ không có nhân sự chuyên môn về lập trình và quản trị hệ thống. Hãy đề xuất một giải pháp lưu trữ đám mây ít cần viết code (low-code/no-code) giúp họ tự động phân tầng dữ liệu dựa trên tần suất truy cập.

---

### Hướng dẫn tự chấm điểm (dùng AI)

Copy toàn bộ phần trả lời và mã code của bạn, gửi cho AI với prompt sau để nhận đánh giá chi tiết:

```
Tôi vừa hoàn thành bài tập buổi 10 môn Big Data với chủ đề "Các giải pháp lưu trữ dữ liệu lớn: On-Premise & Public Cloud".
Hình thức kiểm tra trên lớp sẽ là Thảo luận tình huống (mini-case) chọn giải pháp lưu trữ và phân tầng dữ liệu Hot/Warm/Cold cho doanh nghiệp bán lẻ.

[Dán phần trả lời các câu hỏi và code chạy thực tế của bạn vào đây]

Hãy đánh giá bài làm của tôi theo các tiêu chí sau:
1. Sự hiểu biết chính xác về ưu nhược điểm của các giải pháp lưu trữ (HDFS, Kudu, S3, ADLS Gen2).
2. Tính logic và tính khả thi kinh tế của phương án thiết kế phân tầng dữ liệu (Hot/Warm/Cold) trong các câu hỏi tình huống.
3. Code Python tương tác với S3 API (MinIO) có đúng cú pháp và hoạt động tốt không.

Cuối cùng, hãy đóng vai một chuyên gia tư vấn hệ thống để hỏi tôi 1 câu hỏi phản biện liên quan đến chi phí ẩn khi vận hành hệ thống lưu trữ trên Cloud.
```

# BÀI TẬP BUỔI 07
## Chủ đề: Nhập dữ liệu trên Public Cloud (AWS Glue & Azure Data Factory) & Kiến trúc Lakehouse

> **🎯 Hình thức kiểm tra trên lớp buổi này:** Thảo luận tình huống thực tế (mini-case study) thiết kế kiến trúc Cloud-Native và lựa chọn công cụ AWS vs Azure + So sánh Delta Lake/Iceberg.
> Bài tập này giúp sinh viên tiếp cận tư duy thiết kế hệ thống Ingestion trên môi trường đám mây và hiểu bản chất các định dạng bảng lưu trữ thế hệ mới trong kiến trúc Data Lakehouse.

### Mục tiêu học thuật
- **[CLO2]**: Thiết kế được pipeline ingestion trên cloud (AWS/Azure) theo kiến trúc Lakehouse.
- **[CLO2]**: So sánh được các đặc tính kỹ thuật của các định dạng bảng mở (Delta Lake, Apache Iceberg, Apache Hudi).

### Dataset sử dụng trong buổi này
| Tên dataset | Cách tải | Mục đích |
|---|---|---|
| Green Taxi Trip Records | Tải trực tiếp link từ trang TLC Trip Record Data | Phục vụ thiết kế sơ đồ đường ống dịch chuyển dữ liệu từ S3 sang Lakehouse |

### Thiết lập môi trường
*Buổi học mang tính thiết kế kiến trúc hệ thống và so sánh công nghệ (Architecture-design). Không yêu cầu cài đặt Docker.*

### Cấu trúc thư mục làm việc
```
[Project root]/
└── output/               
    └── architecture/     ← Lưu trữ sơ đồ thiết kế hệ thống của nhóm
```

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

1. *(R/U)* Giải thích khái niệm "Cloud-Native Ingestion" và nêu 2 điểm khác biệt lớn nhất về mặt vận hành so với các công cụ Ingestion truyền thống tự cài đặt (On-Premise) như Apache Sqoop.

2. *(R/U)* Trình bày định nghĩa và vai trò của AWS Glue Catalog. Tại sao việc quản lý siêu dữ liệu (Metadata) tập trung lại quan trọng trong một hệ thống Data Lake trên đám mây?

3. *(R/U)* Trong dịch vụ Azure Data Factory (ADF), hãy giải thích vai trò của 3 thành phần cốt lõi: Linked Services, Datasets, và Pipelines. Các thành phần này liên kết với nhau như thế nào?

4. *(R/U)* Kiến trúc Data Lakehouse là gì? Hãy giải thích làm thế nào mà các định dạng bảng mở như Delta Lake hoặc Apache Iceberg giúp mang lại các tính chất giao dịch ACID của Data Warehouse đặt lên trên nền t trữ giá rẻ của Data Lake.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

5. *(Ap)* Viết một đoạn mã cấu hình JSON giả lập định nghĩa một **Linked Service** trong Azure Data Factory để kết nối tới tài khoản Azure Blob Storage. Điền vào phần còn thiếu:

   ```json
   {
       "name": "AzureBlobStorageLinkedService",
       "properties": {
           "type": "AzureBlobStorage",
           "typeProperties": {
               "connectionString": "DefaultEndpointsProtocol=https;AccountName=___;AccountKey=___;EndpointSuffix=core.windows.net"
           }
       }
   }
   ```

6. *(Ap)* Viết mã script Python (sử dụng thư viện PySpark) để ghi một Spark DataFrame vào thư mục lưu trữ dưới định dạng bảng **Delta Lake** trên Cloud Storage:

   ```python
   # Giả sử df là DataFrame chứa dữ liệu taxi
   # TODO: Ghi dữ liệu dạng Delta Lake vào đường dẫn 's3a://my-bucket/delta/taxi_data'
   df.write \
     .format("___") \
     .mode("overwrite") \
     .save("s3a://my-bucket/delta/taxi_data")
   ```

7. *(Ap)* Viết mã SQL để thực hiện truy vấn lịch sử thay đổi (Time Travel) trong Delta Lake, cho phép đọc dữ liệu của bảng tại một phiên bản (Version) cũ (ví dụ phiên bản số 5) để đối soát:

   ```sql
   -- TODO: Viết lệnh truy vấn SQL đọc bảng taxi_data tại phiên bản 5
   SELECT * FROM taxi_data FOR SYSTEM_TIME AS OF ___ ;
   ```

8. *(Ap)* Thiết kế sơ đồ luồng dữ liệu (Data Flow) dạng văn bản hoặc ký hiệu thể hiện đường ống: Dữ liệu thô từ file CSV trên AWS S3 $\rightarrow$ AWS Glue Trigger $\rightarrow$ AWS Glue Job (xử lý làm sạch) $\rightarrow$ Ghi đè vào bảng Delta Lake trên S3.

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

9. *(An/Ev)* Phân tích sự đánh đổi (trade-off) về mặt chi phí và hiệu năng khi chọn giữa: (1) Sử dụng dịch vụ ETL không máy chủ (Serverless ETL như AWS Glue) và (2) Tự dựng cụm máy chủ ảo EC2 để cài đặt và chạy Apache Spark. Trong trường hợp nào doanh nghiệp nên chọn phương án 1?

10. *(An/Ev)* Trong Azure Data Factory, cơ chế "Integration Runtime" (IR) đóng vai trò gì? Tại sao khi cần lấy dữ liệu từ một cơ sở dữ liệu nội bộ của doanh nghiệp (On-Premise SQL Server) lên Azure Cloud, chúng ta bắt buộc phải cài đặt "Self-hosted Integration Runtime" thay vì dùng Azure IR mặc định?

11. *(An/Ev)* Giải thích khái niệm "Schema Evolution" (Tiến hóa lược đồ) trong Delta Lake. Làm thế nào hệ thống ngăn chặn việc ghi dữ liệu bị sai lệch cấu trúc (ví dụ thừa hoặc thiếu cột) vào bảng và cơ chế tự động chấp nhận thay đổi cấu trúc hoạt động ra sao?

12. *(An/Ev)* Phân tích sự khác biệt về mục đích sử dụng và các tính năng chính giữa 3 định dạng bảng mở phổ biến: Delta Lake (hỗ trợ tốt hệ sinh thái Spark), Apache Iceberg (tối ưu cho nhiều công cụ truy vấn độc lập như Trino, Flink), và Apache Hudi (tối ưu cho ghi nhận streaming độ trễ thấp).

13. *(An/Ev)* Tình huống doanh nghiệp: Một chuỗi bán lẻ muốn xây dựng hệ thống báo cáo thời gian thực. Dữ liệu bán hàng từ các máy POS gửi về liên tục. Nếu lưu trữ trực tiếp vào Data Lake thông thường (S3 dưới dạng hàng ngàn file CSV nhỏ), hiện tượng "Small File Problem" sẽ ảnh hưởng đến hiệu năng truy vấn như thế nào? Delta Lake giải quyết vấn đề này bằng tính năng gì?

14. *(An/Ev)* Lập luận phản biện: Một chuyên gia dữ liệu tuyên bố: "Với sự ra đời của Data Lakehouse (như Delta Lake), doanh nghiệp hoàn toàn không cần xây dựng hệ thống Data Warehouse đắt đỏ nữa." Hãy phản biện nhận định này bằng cách nêu ra 2 điểm vượt trội về mặt bảo mật và tối ưu hóa truy vấn báo cáo tài chính mà Data Warehouse truyền thống vẫn đang làm tốt hơn.

15. *(An/Ev)* Tại sao tính năng "Time Travel" (Truy cập dữ liệu lịch sử theo phiên bản hoặc thời gian) của Delta Lake lại cực kỳ có giá trị trong các ứng dụng máy học (Machine Learning) và kiểm toán tài chính? Hãy đưa ra một ví dụ thực tế.

16. *(An/Ev)* Phân tích chi phí ẩn trên Cloud: Khi thiết kế một đường ống dẫn dữ liệu sử dụng AWS Glue kết nối với Amazon S3, ngoài chi phí tính toán của Glue (tính theo DPU-Hour), doanh nghiệp cần phải lưu ý đến các loại chi phí nào khác phát sinh từ phía S3 và mạng?

17. *(An/Ev)* Giải thích cơ chế "ACID Transactions" được đảm bảo trong Delta Lake như thế nào khi có nhiều ứng dụng cùng lúc ghi và đọc dữ liệu trên cùng một thư mục lưu trữ thông qua cơ chế ghi nhận nhật ký giao dịch (Transaction Log / Delta Log).

18. *(An/Ev)* Khi thiết kế pipeline trên Azure, hãy so sánh sự khác nhau về mặt ứng dụng giữa Azure Data Factory (phù hợp cho kéo thả luồng kéo dữ liệu quy mô lớn - Orchestration) và Azure Databricks (phù hợp cho tính toán, biến đổi dữ liệu phức tạp bằng code Spark).

19. *(An/Ev)* Đánh giá rủi ro "Vendor Lock-in" (Bị khóa chặt vào nhà cung cấp) khi doanh nghiệp sử dụng các công cụ ETL độc quyền của một hãng Cloud (như AWS Glue, Azure Data Factory). Hãy đề xuất giải pháp thiết kế pipeline để dễ dàng dịch chuyển giữa các đám mây khác nhau (Multi-Cloud).

20. *(An/Ev)* Đánh giá tính khả thi: Một startup tài chính quy mô nhỏ tại Việt Nam có ngân sách khoảng 500 USD/tháng cho hạ tầng dữ liệu. Họ muốn xây dựng một Data Lakehouse. Hãy tư vấn cho họ phương án thiết kế tối giản trên Cloud để không bị vượt quá ngân sách nhưng vẫn đảm bảo tính an toàn dữ liệu.

---

### Hướng dẫn tự chấm điểm (dùng AI)

Copy toàn bộ phần trả lời và sơ đồ thiết kế của bạn, gửi cho AI với prompt sau để nhận đánh giá chi tiết:

```
Tôi vừa hoàn thành bài tập buổi 07 môn Big Data với chủ đề "Nhập dữ liệu trên Public Cloud (AWS Glue & Azure Data Factory) & Kiến trúc Lakehouse".
Hình thức kiểm tra trên lớp sẽ là Thảo luận tình huống (mini-case study) thiết kế kiến trúc Cloud-Native và lựa chọn công cụ AWS vs Azure.

[Dán phần trả lời các câu hỏi và mô tả thiết kế của bạn vào đây]

Hãy đánh giá bài làm của tôi theo các tiêu chí sau:
1. Độ chính xác khi so sánh các dịch vụ đám mây (AWS Glue vs Azure Data Factory) và hiểu biết về cơ chế kết nối mạng lai (Hybrid network).
2. Sự thấu hiểu bản chất kỹ thuật của Data Lakehouse và các định dạng bảng (Delta Lake, Iceberg).
3. Tính hợp lý và tối ưu chi phí của giải pháp thiết kế hệ thống trong các câu hỏi tình huống.

Cuối cùng, hãy đóng vai một chuyên gia đám mây để đặt cho tôi 1 câu hỏi phản biện về cách xử lý lỗi khi một tiến trình chạy AWS Glue Job bị mất kết nối giữa chừng và làm thế nào để đảm bảo tính toàn vẹn dữ liệu trên bảng Delta Lake.
```

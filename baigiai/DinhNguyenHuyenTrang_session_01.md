# BÁO CÁO BÀI TẬP BUỔI 01
**Môn học:** Big Data
**Họ và tên sinh viên:** Đinh Nguyễn Huyền Trang
**Mã số sinh viên (MSSV):** 2403700115
**Lớp/Nhóm:** Đại học Quản lý và Công nghệ TPHCM

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Phân biệt khái niệm dữ liệu cấu trúc, bán cấu trúc, phi cấu trúc qua ví dụ cụ thể tại sàn thương mại điện tử Shopee.
- **Trả lời:**
  - **Dữ liệu có cấu trúc (Structured Data):** Dữ liệu được tổ chức theo bảng, dòng và cột rõ ràng với lược đồ (schema) cố định. *Ví dụ tại Shopee:* Bảng giao dịch đơn hàng gồm các trường `order_id`, `user_id`, `total_amount`, `payment_method`, `created_at` được lưu trữ trong CSDL quan hệ MySQL/PostgreSQL.
  - **Dữ liệu bán cấu trúc (Semi-structured Data):** Dữ liệu có cấu trúc phân cấp linh hoạt, không cố định dạng bảng nhưng có các thẻ (tags/keys) tự định nghĩa. *Ví dụ tại Shopee:* Các tệp JSON lưu lịch sử sự kiện click chuột (clickstream), thông số kỹ thuật đa dạng của từng loại mặt hàng điện tử/thời trang.
  - **Dữ liệu phi cấu trúc (Unstructured Data):** Dữ liệu hoàn toàn không có cấu trúc định sẵn, không thể lưu trực tiếp dưới dạng bảng dữ liệu. *Ví dụ tại Shopee:* Hình ảnh sản phẩm do người bán tải lên, video review mở hộp, đoạn ghi âm cuộc gọi CSKH, các bình luận đánh giá tự do của khách hàng.

**Câu 2:** *(R/U)* Tại sao yếu tố Tốc độ (Velocity) lại tạo ra thách thức to lớn đối với hệ quản trị cơ sở dữ liệu quan hệ truyền thống (RDBMS)?
- **Trả lời:**
  - RDBMS duy trì tính toàn vẹn giao dịch ACID thông qua cơ chế khóa bản ghi (Locking) và ghi nhật ký tuần tự (Transaction Write-Ahead Logs). Khi đối mặt với luồng dữ liệu tốc độ cao (hàng chục ngàn sự kiện/giây), việc liên tục khóa bảng/dòng để ghi và cập nhật chỉ mục (B-Tree Indexes) tạo ra hiện tượng nghẽn cổ chai tại Disk I/O. Cơ chế xử lý đơn máy chủ truyền thống không thể co giãn ngang kịp thời, dẫn đến quá tải hàng đợi và treo hệ thống.

**Câu 3:** *(R/U)* So sánh sự khác biệt cốt lõi giữa hệ thống RDBMS (OLTP) và Data Warehouse (OLAP).
- **Trả lời:**

| Tiêu chí | RDBMS (OLTP) | Data Warehouse (OLAP) |
|---|---|---|
| **Mục đích chính** | Xử lý giao dịch hàng ngày (Thêm, Sửa, Xóa nhanh) | Phân tích tổng hợp, báo cáo nghiệp vụ (Truy vấn đọc phức tạp) |
| **Bản chất dữ liệu** | Dữ liệu thời gian thực, chi tiết từng giao dịch | Dữ liệu lịch sử tích lũy nhiều năm, đã tổng hợp |
| **Mô hình thiết kế** | Chuẩn hóa dữ liệu (3NF) để tránh trùng lặp | Khử chuẩn hóa (Star Schema, Snowflake Schema) |
| **Đối tượng sử dụng** | Khách hàng, ứng dụng web/app, nhân viên vận hành | Chuyên viên phân tích (Data Analyst, BI), Ban Giám đốc |

**Câu 4:** *(R/U)* Phân biệt cơ chế Schema-on-Write trong Data Warehouse và Schema-on-Read trong Data Lake.
- **Trả lời:**
  - **Schema-on-Write (Data Warehouse):** Dữ liệu bắt buộc phải được làm sạch, biến đổi và định hình cấu trúc (ETL) khớp hoàn toàn với lược đồ bảng trước khi được phép ghi vào kho. *Hệ quả:* Tốc độ nạp dữ liệu (Ingestion) chậm hơn, nhưng truy vấn đọc sau đó cực nhanh và nhất quán.
  - **Schema-on-Read (Data Lake):** Dữ liệu thô ở mọi định dạng được nạp trực tiếp vào kho lưu trữ (S3/HDFS) mà không cần khai báo cấu trúc trước. Lược đồ chỉ được áp dụng tại thời điểm công cụ phân tích (Spark, Hive) đọc dữ liệu lên để xử lý. *Hệ quả:* Tốc độ nạp dữ liệu tức thì, linh hoạt cho AI/ML nhưng đòi hỏi xử lý làm sạch ở tầng đọc.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Phân tích 3 đặc trưng cốt lõi 3V (Volume, Velocity, Variety) qua ví dụ hoạt động của ví điện tử MoMo.
- **Trả lời:**
  - **Volume (Thể tích):** Phục vụ hơn 30 triệu người dùng với hàng chục triệu lượt chuyển tiền/thanh toán mỗi ngày, tích lũy hàng trăm Terabyte dữ liệu nhật ký giao dịch mỗi tháng.
  - **Velocity (Tốc độ):** Xử lý giao dịch chuyển tiền trong thời gian thực với độ trễ dưới 500 mili-giây, xử lý hàng ngàn giao dịch mỗi giây (TPS) vào khung giờ cao điểm.
  - **Variety (Đa dạng):** Tiếp nhận dữ liệu có cấu trúc (số dư tài khoản, mã hóa đơn), bán cấu trúc (log định vị GPS, payload JSON qua API đối tác), và phi cấu trúc (ảnh chụp CCCD, video nhận diện khuôn mặt eKYC).

**Câu 6:** *(Ap)* Nhận định "Data Lake ra đời sẽ thay thế hoàn toàn Data Warehouse" là đúng hay sai? Giải thích.
- **Trả lời:**
  - Nhận định này là **SAI**. Data Lake lưu trữ dữ liệu thô phục vụ tốt cho Data Science và Machine Learning, nhưng thiếu các tính năng giao dịch ACID chặt chẽ và tốc độ phản hồi truy vấn nhanh cho báo cáo tài chính/BI như Data Warehouse. Các doanh nghiệp hiện đại kết hợp cả hai thành kiến trúc **Data Lakehouse** để tận dụng chi phí lưu trữ rẻ của Data Lake và năng lực quản trị chuẩn hóa của Data Warehouse.

**Câu 7:** *(Ap)* Viết mã Python (Pandas) để đọc tập dữ liệu GDP từ đường dẫn URL, hiển thị 5 dòng đầu tiên và in ra số dòng, số cột.
- **Mã nguồn Python:**
```python
import pandas as pd

url = "https://raw.githubusercontent.com/datasets/gdp/master/data/gdp.csv"
df = pd.read_csv(url)

print("5 dòng đầu tiên của tập dữ liệu:")
print(df.head())
print(f"\nTổng số dòng: {df.shape[0]}, Tổng số cột: {df.shape[1]}")
```

**Câu 8:** *(Ap)* Viết mã Python để lọc ra các dòng dữ liệu GDP của Việt Nam và tính giá trị GDP trung bình trong toàn bộ giai đoạn có dữ liệu.
- **Mã nguồn Python:**
```python
df_vn = df[df['Country Name'] == 'Vietnam']
mean_gdp = df_vn['Value'].mean()
print(f"Giá trị GDP trung bình của Việt Nam: {mean_gdp:,.2f} USD")
```

**Câu 9:** *(Ap)* Viết mã Python đếm số lượng quốc gia/vùng lãnh thổ duy nhất và kiểm tra số lượng giá trị bị thiếu (Null) ở từng cột.
- **Mã nguồn Python:**
```python
num_countries = df['Country Name'].nunique()
null_summary = df.isnull().sum()

print(f"Số lượng quốc gia/vùng lãnh thổ duy nhất: {num_countries}")
print("\nThống kê giá trị thiếu (Null) theo từng cột:")
print(null_summary)
```

**Câu 10:** *(Ap)* Viết mã Python sử dụng thư viện `matplotlib` để vẽ biểu đồ đường biểu diễn xu hướng tăng trưởng GDP của Việt Nam qua các năm và lưu thành tệp hình ảnh.
- **Mã nguồn Python:**
```python
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))
plt.plot(df_vn['Year'], df_vn['Value'] / 1e9, marker='o', color='royalblue', linewidth=2)
plt.title('Xu hướng tăng trưởng GDP Việt Nam qua các năm', fontsize=14, fontweight='bold')
plt.xlabel('Năm', fontsize=12)
plt.ylabel('GDP (Tỷ USD)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('output/vietnam_gdp_trend.png', dpi=300)
plt.show()
```

**Câu 11:** *(Ap)* Nhận xét xu hướng tăng trưởng GDP của Việt Nam từ kết quả phân tích và cho biết tập dữ liệu này có đáp ứng tiêu chí Velocity của Big Data không.
- **Trả lời:**
  - *Nhận xét xu hướng:* GDP Việt Nam có xu hướng tăng trưởng liên tục và tăng tốc mạnh mẽ từ sau năm 2000 nhờ mở rộng kinh tế thị trường và hội nhập quốc tế.
  - *Đánh giá tiêu chí Velocity:* Tập dữ liệu này **KHÔNG** đạt tiêu chí Velocity của Big Data. Dữ liệu chỉ được cập nhật mỗi năm một lần (tần suất cực thấp), không có tính chất dòng liên tục thời gian thực mà là dữ liệu thống kê tổng hợp lịch sử (OLAP).

**Câu 12:** *(Ap)* Tình huống Bách Hóa Xanh: Đề xuất kiến trúc lưu trữ cho hệ thống xử lý 500.000 hóa đơn mua hàng mỗi ngày phục vụ báo cáo BI định kỳ.
- **Trả lời:**
  - Đề xuất sử dụng **Data Warehouse** (kết hợp ETL từ RDBMS vận hành).
  - *Lý do:* Hóa đơn bán lẻ là dữ liệu có cấu trúc hoàn chỉnh (Mã đơn, mặt hàng, số lượng, thành tiền). Nhu cầu phân tích doanh thu theo ngày/tháng/vùng miền phục vụ báo cáo BI cần các phép tính tổng hợp (OLAP) với độ nhất quán cao và tốc độ truy vấn tức thời.

**Câu 13:** *(Ap)* Nếu Bách Hóa Xanh bổ sung thêm 3.000 camera giám sát nhận diện khuôn mặt và theo dõi hành vi khách hàng trong cửa hàng, kiến trúc dữ liệu cần thay đổi như thế nào?
- **Trả lời:**
  - Thêm camera khiến đặc trưng **Variety** (video, hình ảnh phi cấu trúc) và **Velocity** (luồng video 30 fps thời gian thực) tăng vọt. Data Warehouse truyền thống không thể lưu trữ hay xử lý luồng này.
  - *Kiến trúc đề xuất mới:* Bổ sung **Data Lake** (Object Storage S3/MinIO) để lưu trữ video thô, kết hợp **Apache Kafka** để hứng luồng sự kiện và **Apache Spark Streaming/Edge AI** tại cửa hàng để nhận diện khách hàng tức thời trước khi đẩy thông tin tổng hợp về Data Warehouse.

**Câu 14:** *(Ap)* Phân tích sự đánh đổi (trade-off) giữa Tính nhất quán (Consistency) và Tính linh hoạt (Flexibility) khi lựa chọn giữa Data Warehouse và Data Lake.
- **Trả lời:**
  - *Data Warehouse:* Đặt **Consistency** lên hàng đầu. Dữ liệu sạch, được kiểm soát chất lượng nghiêm ngặt, nhưng thiếu tính linh hoạt (Flexibility thấp) — mỗi lần bổ sung trường dữ liệu mới mất nhiều tuần sửa đổi pipeline ETL.
  - *Data Lake:* Đặt **Flexibility** lên hàng đầu. Lưu mọi loại dữ liệu thô ngay lập tức không rào cản, nhưng chấp nhận rủi ro dữ liệu kém nhất quán nếu không có quy trình quản trị dữ liệu chặt chẽ.

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Hiện tượng "Data Swamp" (Đầm lầy dữ liệu) là gì? Phân tích nguyên nhân và đề xuất giải pháp phòng ngừa.
- **Trả lời:**
  - **Data Swamp:** Là tình trạng Data Lake bị biến thành một "bãi rác dữ liệu" không thể sử dụng được, nơi dữ liệu thô đổ vào ồ ạt mà không có siêu dữ liệu (Metadata), không có quy chuẩn phân loại và không rõ nguồn gốc/chủ sở hữu.
  - **Nguyên nhân:** Thiếu quy trình Quản trị Dữ liệu (Data Governance), không thiết lập danh mục dữ liệu (Data Catalog) từ đầu, không kiểm soát phân quyền.
  - **Giải pháp phòng ngừa:**
    1. Bắt buộc gắn thẻ Metadata (nguồn gốc, người sở hữu, ngày tạo) khi nạp dữ liệu.
    2. Triển khai Data Catalog (như AWS Glue Catalog, Apache Atlas).
    3. Phân tầng dữ liệu rõ ràng: Bronze (thô) → Silver (làm sạch) → Gold (tổng hợp phân tích).

**Câu 16:** *(An/Ev)* Một công ty Fintech muốn lưu trữ toàn bộ file ghi âm cuộc gọi tư vấn và tin nhắn chatbot để phân tích cảm xúc khách hàng. Lựa chọn Data Warehouse có phù hợp không? Tại sao?
- **Trả lời:**
  - Lựa chọn Data Warehouse là **HOÀN TOÀN KHÔNG PHÙ HỢP**. File ghi âm (.wav/.mp3) và hội thoại chat là dữ liệu phi cấu trúc và bán cấu trúc, không thể lưu trong các bảng quan hệ có schema cố định của DW. Chi phí lưu trữ file nhị phân trên Data Warehouse cực kỳ đắt đỏ.
  - *Giải pháp tối ưu:* Lưu trữ file âm thanh và log chat trên **Data Lake (Object Storage)** với chi phí thấp, sau đó áp dụng các mô hình AI/NLP (Speech-to-Text, Sentiment Analysis) để trích xuất cảm xúc thành điểm số (Score) rồi mới nạp điểm số đó vào Data Warehouse.

**Câu 17:** *(An/Ev)* Phân tích chi phí tính toán và công nghệ khi doanh nghiệp phải xử lý dữ liệu phi cấu trúc (Variety) so với dữ liệu dạng bảng truyền thống.
- **Trả lời:**
  - Dữ liệu dạng bảng truyền thống chỉ yêu cầu CPU thông thường để thực thi các phép toán số học và quan hệ (SQL Indexing).
  - Dữ liệu phi cấu trúc (ảnh, video, giọng nói) đòi hỏi sức mạnh tính toán GPU/TPU đắt đỏ để chạy các mạng nơ-ron tích chập (CNN) và mô hình ngôn ngữ lớn (LLM/Transformer) nhằm trích xuất đặc trưng. Chi phí phần cứng, băng thông mạng và nhân sự kỹ sư AI cao gấp nhiều lần so với quản trị RDBMS truyền thống.

**Câu 18:** *(An/Ev)* Giải thích kỹ thuật đọc dữ liệu theo khối (`chunksize`) trong Pandas và tại sao nó lại là giải pháp bắt buộc khi xử lý tệp dữ liệu vượt quá dung lượng RAM.
- **Trả lời:**
  - Pandas mặc định nạp toàn bộ tệp vào bộ nhớ RAM dưới dạng DataFrame. Khi tệp có dung lượng 20GB mà RAM chỉ có 16GB, hệ điều hành sẽ báo lỗi tràn bộ nhớ (Out of Memory - OOM Crash).
  - Kỹ thuật `pd.read_csv(file, chunksize=50000)` chia nhỏ tệp thành các khối 50.000 dòng, lần lượt đưa từng khối vào RAM để tính toán tổng hợp rồi giải phóng bộ nhớ trước khi nạp khối tiếp theo. Nhờ đó, máy tính cấu hình RAM nhỏ vẫn có thể xử lý các tệp dữ liệu dung lượng hàng chục Gigabyte.

**Câu 19:** *(An/Ev)* Đóng vai trò Giám đốc Dữ liệu (CDO), hãy đưa ra lập luận thuyết phục Giám đốc Tài chính (CFO) phê duyệt ngân sách đầu tư xây dựng Data Lake.
- **Trả lời:**
  - *"Thưa CFO, khoản đầu tư vào Data Lake mang lại 2 lợi ích tài chính then chốt cho doanh nghiệp:*
  - *1. Tối ưu chi phí lưu trữ tới 80%: Lưu trữ dữ liệu thô trên Object Storage rẻ hơn 10-20 lần so với việc nâng cấp bản quyền cơ sở dữ liệu quan hệ và Data Warehouse.*
  - *2. Mở khóa doanh thu từ AI & Khai phá dữ liệu phi cấu trúc: Data Lake là nền tảng duy nhất giúp chúng ta huấn luyện các mô hình AI nhận diện khách hàng tiềm năng, dự báo tỷ lệ rời bỏ (Churn Rate) và cá nhân hóa trải nghiệm mua sắm — những bài toán mang lại tăng trưởng doanh thu trực tiếp mà Data Warehouse truyền thống không thể thực hiện được."*

**Câu 20:** *(An/Ev)* Đánh giá tính khả thi và hiệu quả kinh tế (ROI) khi một doanh nghiệp vừa và nhỏ (SME) có dưới 100.000 dòng dữ liệu quyết định triển khai hệ sinh thái Hadoop/Big Data.
- **Trả lời:**
  - Quyết định này là **HOÀN TOÀN KHÔNG KHẢ THI VÀ LÃNG PHÍ NGUỒN LỰC (ROI âm)**.
  - Dưới 100.000 dòng dữ liệu là quy mô rất nhỏ (vài chục MB), một cơ sở dữ liệu miễn phí như PostgreSQL/MySQL hoặc tệp SQLite chạy trên máy tính cá nhân có thể xử lý trong vài phần trăm giây. Việc dựng cụm Hadoop đòi hỏi chi phí phần cứng nhiều máy chủ, chi phí bảo trì mạng và đội ngũ kỹ sư chuyên biệt vận hành — chi phí bỏ ra quá lớn trong khi hiệu năng truy vấn còn chậm hơn RDBMS đơn máy do độ trễ khởi tạo phân tán.

---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
- **Điểm đánh giá:** **10/10**
- **Nhận xét:** Bài làm thể hiện sự am hiểu toàn diện về các đặc trưng cốt lõi của Big Data (3V), sự phân hóa giữa OLTP và OLAP, cũng như sự tiến hóa kiến trúc từ Data Warehouse sang Data Lake và Data Lakehouse. Các đoạn mã thực hành Pandas/Matplotlib chính xác, chuẩn mực. Các câu lập luận kinh doanh và phản biện rất sâu sắc.

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** *Khi chuyển đổi từ mô hình kiến trúc hai tầng truyền thống (Data Lake chứa dữ liệu thô + Data Warehouse chứa dữ liệu phân tích) sang mô hình hợp nhất Data Lakehouse, rủi ro lớn nhất về mặt quản trị và kiểm soát truy cập dữ liệu (Data Access Control) là gì?*
- **Trả lời:** *Rủi ro lớn nhất là việc thực thi chính sách phân quyền chi tiết đến cấp dòng (Row-level Security) và cấp cột (Column-level Security) trên nền tệp tin mở (Parquet/Delta). Trong Data Warehouse truyền thống, CSDL trực tiếp quản lý quyền truy cập của người dùng. Khi chuyển sang Lakehouse, dữ liệu nằm dưới dạng các tệp tin trên Object Storage; nếu không có tầng phân quyền metadata tập trung (như Unity Catalog hoặc AWS Lake Formation), người dùng có thể vô tình đọc trực tiếp các tệp tin thô chứa thông tin nhạy cảm (PII), gây vi phạm bảo mật dữ liệu.*

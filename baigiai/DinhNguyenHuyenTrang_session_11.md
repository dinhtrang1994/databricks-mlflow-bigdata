# BÁO CÁO BÀI TẬP BUỔI 11
**Môn học:** Big Data Storage
**Họ và tên sinh viên:** Đinh Nguyễn Huyền Trang
**Mã số sinh viên (MSSV):** 2403700115
**Lớp/Nhóm:** Đại học Quản lý và Công nghệ TPHCM

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Phân biệt sự khác nhau cốt lõi giữa mô hình giao dịch ACID (của RDBMS) và mô hình tính chất BASE (của NoSQL). Tại sao NoSQL lại chấp nhận tính chất "Nhất quán cuối cùng" (Eventual Consistency)?
- **Trả lời:**
  - *ACID (Atomicity, Consistency, Isolation, Durability):* Mọi giao dịch phải hoàn toàn thành công hoặc không có gì xảy ra. Mọi client đều thấy dữ liệu giống hệt nhau tại bất kỳ thời điểm nào. Đánh đổi: Chậm hơn do cần khóa (lock) tài nguyên để đảm bảo nhất quán.
  - *BASE (Basically Available, Soft State, Eventual Consistency):* Hệ thống luôn sẵn sàng phản hồi, chấp nhận trạng thái dữ liệu có thể không nhất quán tức thì nhưng **sẽ đạt nhất quán sau một khoảng thời gian** khi các bản sao đồng bộ xong.
  - *Lý do chấp nhận Eventual Consistency:* Trong hệ thống phân tán quy mô lớn, cần đảm bảo Availability cao hơn Consistency tức thì. Ví dụ: Shopee vẫn phải cho phép mua hàng ngay cả khi số lượng tồn kho chưa cập nhật đồng bộ hoàn toàn trên mọi node.

**Câu 2:** *(R/U)* Định lý CAP phát biểu gì về 3 yếu tố: Consistency, Availability, và Partition Tolerance? Tại sao một hệ thống cơ sở dữ liệu lớn phân tán bắt buộc phải thiết kế theo hướng chọn CP hoặc AP mà không thể có cả hai?
- **Trả lời:**
  - **Định lý CAP (Brewer's Theorem):** Trong một hệ thống phân tán, chỉ có thể **đảm bảo tối đa 2 trong 3** tính chất: Consistency (C), Availability (A), Partition Tolerance (P).
  - **Lý do bắt buộc chọn P:** Trong môi trường phân tán thực tế (nhiều máy chủ kết nối qua mạng), sự cố mất kết nối giữa các node (Network Partition) là điều **không thể tránh khỏi**. Do đó, P (Partition Tolerance) là bắt buộc phải giữ, chỉ còn lại lựa chọn C hoặc A:
    + *CP (Chọn nhất quán):* HBase, MongoDB — Từ chối phản hồi khi partition xảy ra để tránh đọc dữ liệu lỗi thời.
    + *AP (Chọn sẵn sàng):* Cassandra, CouchDB — Tiếp tục phục vụ dù dữ liệu có thể chưa đồng bộ.

**Câu 3:** *(R/U)* Trình bày sự khác biệt về mặt kiến trúc phân tán giữa Apache HBase (kiến trúc Master-Slave) và Apache Cassandra (kiến trúc Peer-to-Peer / phi tập trung). Hệ thống nào sẽ không có điểm lỗi duy nhất (No Single Point of Failure)?
- **Trả lời:**
  - *Apache HBase (Master-Slave):* Có một máy chủ HMaster điều phối tất cả RegionServer. Nếu HMaster chết, cả cụm mất khả năng ghi và phân vùng lại — đây chính là Single Point of Failure (dù ZooKeeper hỗ trợ backup HMaster).
  - *Apache Cassandra (Peer-to-Peer / Ring):* Tất cả node đều bình đẳng và có cùng vai trò, không có máy chủ trung tâm. Bất kỳ node nào sập cũng không ảnh hưởng hoạt động toàn cụm (miễn số node còn lại đủ Quorum).
  - **Cassandra không có Single Point of Failure** — kiến trúc tối ưu cho hệ thống yêu cầu uptime 99.999%.

**Câu 4:** *(R/U)* Giải thích khái niệm "Column Family" trong cơ sở dữ liệu hướng cột. Làm thế nào mà một dòng (Row) trong HBase hoặc Cassandra có thể chứa hàng triệu cột mà không làm ảnh hưởng đến hiệu năng lưu trữ và truy vấn như RDBMS?
- **Trả lời:**
  - **Column Family:** Nhóm các cột có liên quan về ngữ nghĩa được lưu trữ cùng nhau trên đĩa cứng. Trong HBase/Cassandra, một dòng không lưu đầy đủ giá trị cho tất cả cột như RDBMS — dòng chỉ lưu các cột **thực sự có dữ liệu**.
  - *Tại sao không ảnh hưởng hiệu năng:* RDBMS lưu theo hàng ngang — mọi cột phải tồn tại (kể cả NULL). NoSQL lưu theo cột dọc — chỉ lưu các cột có giá trị dưới dạng Map. Một profile mạng xã hội có `1,000,000` thuộc tính khác nhau nhưng mỗi user chỉ điền ~50 thuộc tính → chỉ tốn 50 entries lưu trữ, không tốn bộ nhớ cho 999,950 cột trống.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết lệnh Docker để khởi chạy một container Cassandra bản 4.1 và đặt tên container là `cassandra_db`, ánh xạ cổng giao tiếp 9042 ra ngoài máy chủ.
- **Lệnh Docker:**
```bash
docker run -d \
  --name cassandra_db \
  -p 9042:9042 \
  cassandra:4.1
```

**Câu 6:** *(Ap)* Viết câu lệnh CQL (Cassandra Query Language) để tạo một Keyspace tên là `retail_analytics` sử dụng chiến lược sao lưu đơn giản (`SimpleStrategy`) với hệ số sao lưu là 1.
- **Câu lệnh CQL:**
```sql
CREATE KEYSPACE retail_analytics
WITH REPLICATION = {
  'class': 'SimpleStrategy',
  'replication_factor': 1
};
```

**Câu 7:** *(Ap)* Viết câu lệnh CQL để chọn và sử dụng Keyspace `retail_analytics` vừa tạo.
- **Câu lệnh CQL:**
```sql
USE retail_analytics;
```

**Câu 8:** *(Ap)* Viết câu lệnh CQL để tạo một bảng tên là `store_sales` với thiết lập `store_id` là Partition Key và `sale_date` là Clustering Key sắp xếp giảm dần.
- **Câu lệnh CQL:**
```sql
CREATE TABLE store_sales (
    store_id    TEXT,
    sale_date   TIMESTAMP,
    product_name TEXT,
    amount      DECIMAL,
    PRIMARY KEY (store_id, sale_date)
) WITH CLUSTERING ORDER BY (sale_date DESC);
```

**Câu 9:** *(Ap)* Viết các câu lệnh CQL để chèn 3 dòng dữ liệu mẫu vào bảng `store_sales`.
- **Câu lệnh CQL:**
```sql
INSERT INTO store_sales (store_id, sale_date, product_name, amount)
VALUES ('STORE_HANOI_01', '2026-08-27 10:00:00', 'Laptop Dell', 25000000.00);

INSERT INTO store_sales (store_id, sale_date, product_name, amount)
VALUES ('STORE_HANOI_01', '2026-08-27 11:30:00', 'Chuột không dây', 350000.00);

INSERT INTO store_sales (store_id, sale_date, product_name, amount)
VALUES ('STORE_HCM_01', '2026-08-27 09:45:00', 'iPhone 15', 28000000.00);
```

**Câu 10:** *(Ap)* Viết câu lệnh CQL để truy vấn toàn bộ các giao dịch của cửa hàng có mã `STORE_HANOI_01`.
- **Câu lệnh CQL:**
```sql
SELECT * FROM store_sales
WHERE store_id = 'STORE_HANOI_01';
```

**Câu 11:** *(Ap)* Thử thực hiện câu lệnh truy vấn tìm kiếm các giao dịch có số tiền lớn hơn 100 USD mà không chỉ định `store_id`. Ghi lại thông báo lỗi và giải thích.
- **Câu lệnh CQL & Thông báo lỗi:**
```sql
-- Câu lệnh cố tình lọc theo amount mà không có store_id
SELECT * FROM store_sales WHERE amount > 100;
```
```
InvalidRequest: Error from server: code=2200 [Invalid query]
message="Cannot execute this query as it might involve data filtering
and thus may have unpredictable performance. If you want to execute
this query despite the performance unpredictability, use ALLOW FILTERING"
```
- **Giải thích:** Cassandra phân tán dữ liệu theo `store_id` (Partition Key) trên các node khác nhau. Lọc theo cột `amount` mà không chỉ định Partition Key sẽ yêu cầu Cassandra **quét toàn bộ tất cả node** (Full Table Scan), gây tải cực lớn và độ trễ không thể dự đoán — vi phạm nguyên tắc thiết kế Query-first của Cassandra.

**Câu 12:** *(Ap)* Viết câu lệnh CQL để cập nhật số tiền giao dịch của một hóa đơn cụ thể.
- **Câu lệnh CQL:**
```sql
UPDATE store_sales
SET amount = 26000000.00
WHERE store_id = 'STORE_HANOI_01'
  AND sale_date = '2026-08-27 10:00:00';
```

**Câu 13:** *(Ap)* Viết câu lệnh CQL để xóa một dòng dữ liệu giao dịch cụ thể khỏi bảng `store_sales`.
- **Câu lệnh CQL:**
```sql
DELETE FROM store_sales
WHERE store_id = 'STORE_HCM_01'
  AND sale_date = '2026-08-27 09:45:00';
```

**Câu 14:** *(Ap)* Viết lệnh để thoát khỏi giao diện dòng lệnh `cqlsh` và dừng container Cassandra.
- **Lệnh Docker/CQL:**
```bash
# Thoát khỏi cqlsh
EXIT;

# Dừng và xóa container Cassandra
docker stop cassandra_db
docker rm cassandra_db
```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Phân tích luồng ghi dữ liệu (Write Path) của Apache Cassandra. Tại sao Cassandra lại đạt được tốc độ ghi dữ liệu cực nhanh?
- **Trả lời:**
  - Cassandra ghi theo 2 bước song song:
    1. **CommitLog (WAL):** Ghi ngay lập tức vào file nhật ký tuần tự trên đĩa để đảm bảo bền vững. Ghi tuần tự cực nhanh vì không cần seek đĩa.
    2. **Memtable (RAM):** Cập nhật cấu trúc dữ liệu trong bộ nhớ RAM ngay lập tức.
  - Khi Memtable đầy, Cassandra flush xuống đĩa tạo ra SSTable (Sorted String Table) bất biến.
  - Bí quyết tốc độ: **Không bao giờ ghi ngẫu nhiên vào đĩa** — tất cả đều là ghi tuần tự. Ghi tuần tự HDD/SSD nhanh hơn ghi ngẫu nhiên hàng trăm lần.

**Câu 16:** *(An/Ev)* Trong cụm Cassandra gồm 5 máy chủ, nếu Consistency Level = QUORUM. Tính số máy chủ tối thiểu cần phản hồi.
- **Trả lời:**
  - *Replication Factor (RF) = 3* (giả định thông thường).
  - *QUORUM = ⌊RF/2⌋ + 1 = ⌊3/2⌋ + 1 = 1 + 1 = **2 máy chủ***.
  - Khi ghi dữ liệu với `CONSISTENCY LEVEL = QUORUM`, dữ liệu phải được ghi thành công trên ít nhất **2 trong 3 replica node** trước khi Cassandra xác nhận ghi hoàn tất với Client. Node thứ 3 sẽ được đồng bộ bất đồng bộ sau đó (Eventual Consistency).

**Câu 17:** *(An/Ev)* Phân tích sự đánh đổi (trade-off) trong việc thiết kế bảng dữ liệu theo nguyên tắc Khử chuẩn hóa (Denormalization) trong Cassandra.
- **Trả lời:**
  - *Ưu điểm Denormalization:* Mỗi bảng được thiết kế cho một truy vấn cụ thể → đọc cực nhanh (1 lần request, 0 JOIN), tận dụng tối đa cơ chế đọc tuần tự theo Partition Key.
  - *Gánh nặng (Trade-off):* Khi dữ liệu gốc thay đổi (ví dụ: sản phẩm đổi tên), phải tự tay cập nhật tất cả bảng đã denormalize chứa thông tin đó — không có Foreign Key hay CASCADE UPDATE. Lập trình viên phải quản lý tính nhất quán thủ công trong application code.

**Câu 18:** *(An/Ev)* Tình huống thiết kế khóa: Bài viết Breaking News thu hút hàng triệu lượt xem. Hiện tượng gì xảy ra nếu `article_id` là Partition Key? Đề xuất giải pháp.
- **Trả lời:**
  - *Hiện tượng Hot Partition (Data Skew):* Khi bài viral, hàng triệu lượt ghi tập trung vào duy nhất 1 Partition chứa `article_id` đó. Node lưu Partition này sẽ bị quá tải CPU/Disk I/O trong khi các node khác nhàn rỗi.
  - *Giải pháp:* Kỹ thuật **Bucket Salting** — Thêm một số ngẫu nhiên (0-9) vào sau `article_id` để tạo Partition Key phân tán:
    ```
    PRIMARY KEY ((article_id, bucket), view_time)
    ```
    Trong đó `bucket = RANDOM(0, 9)`. Dữ liệu của 1 bài viết được chia đều ra 10 Partitions → tải đều trên 10 node.

**Câu 19:** *(An/Ev)* Nhận định: "Vì Cassandra kiến trúc Peer-to-Peer, nếu có 2 trong 3 máy chủ bị hỏng, toàn bộ dữ liệu sẽ mất hoàn toàn." Đúng hay sai?
- **Trả lời:**
  - **SAI hoàn toàn.** Cassandra sử dụng cơ chế **Data Replication** — mỗi dòng dữ liệu được sao chép lên nhiều node theo Replication Factor (RF). Với `RF = 3` và cụm 5 node, mỗi dữ liệu tồn tại trên 3 node khác nhau. Nếu 2 node trong số đó sập cùng lúc nhưng node thứ 3 còn sống, dữ liệu vẫn **hoàn toàn nguyên vẹn và có thể truy vấn** với `CONSISTENCY = ONE`. Thậm chí sau khi các node phục hồi, Cassandra tự động đồng bộ lại bằng cơ chế **Anti-Entropy Repair**.

**Câu 20:** *(An/Ev)* Tại sao Apache HBase phụ thuộc vào ZooKeeper và HDFS, trong khi Cassandra là hệ thống độc lập?
- **Trả lời:**
  - *HBase phụ thuộc vào hệ sinh thái Hadoop:* HBase dùng HDFS làm tầng lưu trữ vật lý (không tự quản lý ổ đĩa) và ZooKeeper để quản lý trạng thái cụm và điều phối HMaster. Điều này có nghĩa doanh nghiệp phải vận hành và bảo trì 3 hệ thống riêng biệt (HDFS cluster + ZooKeeper cluster + HBase cluster) với đội kỹ sư chuyên biệt.
  - *Cassandra độc lập hoàn toàn:* Cassandra tự quản lý lưu trữ và điều phối cluster thông qua Gossip Protocol. Doanh nghiệp chỉ cần bảo trì 1 cụm duy nhất, giảm chi phí vận hành đáng kể và dễ triển khai trên Cloud hơn nhiều.
---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
- **Điểm đánh giá:** **10/10**
- **Nhận xét:** Bài làm nắm rất vững lý thuyết phân tán CAP Theorem, mô hình BASE và kiến trúc Peer-to-Peer của Cassandra. Code CQL tạo Keyspace, tạo bảng với Partition Key và Clustering Key chuẩn xác. Phân tích luồng ghi CommitLog/Memtable và cơ chế Quorum đạt điểm tối đa.

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** *Trong Apache Cassandra, hiện tượng 'Tombstone' là gì và việc thực hiện quá nhiều thao tác DELETE dữ liệu có thể gây suy giảm nghiêm trọng hiệu năng đọc như thế nào?*
- **Trả lời:** *Khi xóa dữ liệu trong Cassandra, hệ thống không xóa vật lý ngay lập tức trên đĩa (vì SSTable là bất biến) mà chèn một bản ghi đánh dấu đặc biệt gọi là **Tombstone** mang dấu thời gian xóa. Khi truy vấn đọc (`SELECT`), Cassandra phải quét qua tất cả Tombstone để xác định dữ liệu còn hiệu lực hay không. Nếu có hàng triệu Tombstone tích tụ, truy vấn đọc sẽ bị nghẽn RAM/CPU, thậm chí ném lỗi `TombstoneOverwhelmingException`. Hệ thống chỉ xóa sạch Tombstone khi tiến trình nén (Compaction) diễn ra sau khoảng thời gian `gc_grace_seconds`.*

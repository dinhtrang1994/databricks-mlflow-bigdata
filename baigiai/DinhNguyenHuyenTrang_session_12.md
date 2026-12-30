# BÁO CÁO BÀI TẬP BUỔI 12
**Môn học:** Big Data Storage
**Họ và tên sinh viên:** Đinh Nguyễn Huyền Trang
**Mã số sinh viên (MSSV):** 2403700115
**Lớp/Nhóm:** Đại học Quản lý và Công nghệ TPHCM

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Định dạng dữ liệu JSON là gì? Giải thích tại sao MongoDB lại sử dụng định dạng BSON (Binary JSON) thay vì JSON thuần túy để lưu trữ dữ liệu dưới đĩa cứng.
- **Trả lời:**
  - **JSON (JavaScript Object Notation):** Định dạng văn bản thuần (plain text) biểu diễn dữ liệu dạng cặp key-value, có thể chứa mảng và object lồng nhau. Dễ đọc bởi người nhưng chậm khi máy tính phân tích cú pháp.
  - **BSON (Binary JSON):** Phiên bản nhị phân của JSON, được MongoDB dùng để lưu trữ và truyền tải. Lý do chọn BSON:
    1. *Tốc độ đọc/ghi nhanh hơn:* Máy tính xử lý nhị phân nhanh hơn nhiều so với parse văn bản.
    2. *Hỗ trợ thêm kiểu dữ liệu:* BSON thêm các kiểu như `Date`, `Binary`, `ObjectId`, `Decimal128` mà JSON thuần không có.
    3. *Cho phép duyệt nhanh (Traversal):* BSON lưu độ dài mỗi phần tử, giúp bỏ qua (skip) các trường không cần thiết mà không cần đọc toàn bộ document.

**Câu 2:** *(R/U)* Phân biệt cơ chế thiết kế Schema trong MongoDB: Nhúng tài liệu (Embedding Documents) và Tham chiếu tài liệu (Referencing Documents).
- **Trả lời:**
  - *Embedding (Nhúng):* Lưu các tài liệu con trực tiếp bên trong tài liệu cha dưới dạng một trường JSON lồng nhau. Ưu điểm: **Đọc cực nhanh** vì chỉ cần 1 truy vấn duy nhất lấy đầy đủ thông tin. Không cần JOIN.
  - *Referencing (Tham chiếu):* Lưu chỉ `_id` của tài liệu liên quan (tương tự Foreign Key trong RDBMS). Cần 2 truy vấn riêng biệt (hoặc `$lookup` trong Aggregation Pipeline) để lấy đủ dữ liệu.
  - *Khi nào dùng mỗi loại:* Embedding phù hợp khi dữ liệu con ít thay đổi và luôn được đọc cùng nhau. Referencing phù hợp khi dữ liệu con được chia sẻ bởi nhiều tài liệu hoặc kích thước lớn.

**Câu 3:** *(R/U)* Giải thích khái niệm "Schema-less" (Lược đồ linh hoạt) của MongoDB.
- **Trả lời:**
  - MongoDB không yêu cầu định nghĩa cấu trúc bảng (schema) trước khi chèn dữ liệu. Mỗi document trong cùng một collection có thể có tập hợp trường (fields) hoàn toàn khác nhau. Doanh nghiệp có thể thêm trường `color`, `weight`, `discount_rate` cho sản phẩm mới mà không cần ALTER TABLE như RDBMS — không gây downtime, không cần migration script phức tạp. Đây là lợi thế cực lớn khi mô hình kinh doanh thay đổi thường xuyên.

**Câu 4:** *(R/U)* Trình bày nguyên lý hoạt động của đường ống tổng hợp (Aggregation Pipeline) trong MongoDB.
- **Trả lời:**
  - Aggregation Pipeline là chuỗi các **giai đoạn xử lý (Stages)** nối tiếp nhau. Dữ liệu đi vào từ đầu, qua từng stage biến đổi, kết quả của stage trước là đầu vào của stage tiếp theo — tương tự như băng chuyền sản xuất.
  - Các stage phổ biến: `$match` (lọc), `$group` (gom nhóm), `$sort` (sắp xếp), `$project` (chọn cột), `$unwind` (giải nén mảng), `$limit`.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết lệnh Docker để khởi chạy một container MongoDB bản 7.0.
- **Lệnh Docker:**
```bash
docker run -d \
  --name mongodb_db \
  -p 27017:27017 \
  -e MONGO_INITDB_ROOT_USERNAME=mongo_admin \
  -e MONGO_INITDB_ROOT_PASSWORD=mongo_secret_pass \
  mongo:7.0
```

**Câu 6:** *(Ap)* Viết lệnh để truy cập vào MongoDB Shell (`mongosh`).
- **Lệnh Terminal:**
```bash
docker exec -it mongodb_db mongosh \
  --username mongo_admin \
  --password mongo_secret_pass \
  --authenticationDatabase admin
```

**Câu 7:** *(Ap)* Viết lệnh trong `mongosh` để tạo và chuyển sang cơ sở dữ liệu `company_sales`.
- **Lệnh mongosh:**
```javascript
use company_sales
```

**Câu 8:** *(Ap)* Viết câu lệnh JavaScript trong `mongosh` để tạo collection `orders` và chèn 1 document đơn hàng.
- **Câu lệnh mongosh:**
```javascript
db.orders.insertOne({
  order_id: "ORD001",
  customer: "Nguyen Van A",
  status: "COMPLETED",
  items: [
    { product: "Laptop Dell XPS 13", price: 25000000, qty: 1 },
    { product: "Chuot Bluetooth", price: 350000, qty: 2 }
  ],
  created_at: new Date("2026-08-27T10:00:00Z")
})
```

**Câu 9:** *(Ap)* Viết câu lệnh trong `mongosh` để tìm kiếm tất cả document trong collection `orders` có `status` là "COMPLETED".
- **Câu lệnh mongosh:**
```javascript
db.orders.find({ status: "COMPLETED" })
```

**Câu 10:** *(Ap)* Viết câu lệnh sử dụng `updateOne()` để cập nhật trạng thái đơn hàng `ORD999` từ "COMPLETED" thành "SHIPPED".
- **Câu lệnh mongosh:**
```javascript
db.orders.updateOne(
  { order_id: "ORD999" },
  { $set: { status: "SHIPPED" } }
)
```

**Câu 11:** *(Ap)* Viết Aggregation Pipeline gồm 1 giai đoạn `$match` để lọc các đơn hàng "SHIPPED".
- **Câu lệnh mongosh:**
```javascript
db.orders.aggregate([
  { $match: { status: "SHIPPED" } }
])
```

**Câu 12:** *(Ap)* Viết Aggregation Pipeline gồm giai đoạn `$unwind` để giải nén mảng `items`.
- **Câu lệnh mongosh:**
```javascript
db.orders.aggregate([
  { $unwind: "$items" }
])
// Kết quả: Mỗi phần tử trong mảng items trở thành 1 document riêng lẻ
```

**Câu 13:** *(Ap)* Hoàn thiện Aggregation Pipeline để tính tổng doanh thu của từng khách hàng.
- **Câu lệnh mongosh:**
```javascript
db.orders.aggregate([
  { $unwind: "$items" },
  {
    $group: {
      _id: "$customer",
      total_spent: {
        $sum: { $multiply: ["$items.price", "$items.qty"] }
      }
    }
  }
])
```

**Câu 14:** *(Ap)* Thêm giai đoạn `$sort` để sắp xếp danh sách khách hàng theo tổng chi tiêu giảm dần.
- **Câu lệnh mongosh:**
```javascript
db.orders.aggregate([
  { $unwind: "$items" },
  {
    $group: {
      _id: "$customer",
      total_spent: {
        $sum: { $multiply: ["$items.price", "$items.qty"] }
      }
    }
  },
  { $sort: { total_spent: -1 } }
])
```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Phân tích sự đánh đổi giữa Embedding và Referencing khi thông tin địa chỉ khách hàng thay đổi.
- **Trả lời:**
  - *Vấn đề với Embedding:* Nếu địa chỉ khách hàng được nhúng trực tiếp vào mỗi document hóa đơn, khi khách hàng dọn nhà đổi địa chỉ, phải tìm và cập nhật **tất cả** hóa đơn lịch sử của khách đó — có thể hàng ngàn document. Không có cơ chế cascade update tự động. Dữ liệu dễ bị không nhất quán nếu quên cập nhật một số document.
  - *Giải pháp thực tế:* Dùng Referencing cho thông tin khách hàng (chỉ lưu `customer_id`). Hóa đơn chỉ cần cập nhật `customers` collection 1 lần là toàn bộ hóa đơn tự động phản ánh địa chỉ mới qua `$lookup`.

**Câu 16:** *(An/Ev)* Giới hạn 16MB BSON. Rủi ro khi nhúng toàn bộ lịch sử tương tác CSKH vào document khách hàng.
- **Trả lời:**
  - Một khách hàng có 10 năm lịch sử liên hệ, mỗi tháng gọi 5 lần, mỗi cuộc ghi lại log đầy đủ → hàng ngàn entries, có thể vượt 16MB BSON.
  - Khi document chạm đến giới hạn 16MB, MongoDB sẽ **từ chối toàn bộ thao tác update** với lỗi `BSONObjectTooLarge`. Toàn bộ lịch sử tương tác của khách hàng quan trọng đó sẽ không thể ghi thêm được nữa.
  - *Thiết kế đúng:* Tách lịch sử tương tác thành collection riêng `customer_interactions` với `customer_id` làm tham chiếu.

**Câu 17:** *(An/Ev)* So sánh "Replica Set" và "Sharding" trong MongoDB.
- **Trả lời:**
  - *Replica Set (Sao lưu dự phòng):* Sao chép toàn bộ dữ liệu từ Primary sang nhiều Secondary nodes. Mục đích: **High Availability** (tự động failover khi Primary sập) và **Read Scaling** (Secondary có thể phục vụ đọc). Không tăng dung lượng lưu trữ tổng.
  - *Sharding (Phân mảnh):* Chia nhỏ dữ liệu thành nhiều shard (nhóm máy chủ) theo Shard Key. Mục đích: **Horizontal Scaling** — mỗi shard chỉ chứa một phần dữ liệu, tăng tổng dung lượng và tốc độ ghi.
  - *Tại sao tăng Replica không tăng tốc ghi:* Secondary node không nhận ghi trực tiếp từ Client. Ghi phải đi qua Primary. Thêm Secondary chỉ tăng cơ hội đọc phân tán, không giảm tải ghi trên Primary.

**Câu 18:** *(An/Ev)* Tối ưu hóa Aggregation Pipeline: Tác động khi đặt `$sort` trước `$match` trên 50 triệu đơn hàng.
- **Trả lời:**
  - *Khi `$sort` đứng trước `$match`:* MongoDB phải sắp xếp **toàn bộ 50 triệu** document trước, rồi mới lọc. Tốn RAM cực lớn, có thể vượt giới hạn 100MB (phải bật `allowDiskUse: true`) và cực kỳ chậm.
  - *Thứ tự tối ưu: `$match` → `$sort`:* Đặt `$match` đầu tiên để lọc bỏ hầu hết dữ liệu không cần thiết (ví dụ còn 10,000 records sau lọc), sau đó sort 10,000 records này cực nhanh. Giảm 99.98% dữ liệu cần xử lý.

**Câu 19:** *(An/Ev)* Hệ thống quản lý kho vận với yêu cầu ACID tuyệt đối — MongoDB có phải lựa chọn khôn ngoan?
- **Trả lời:**
  - MongoDB **không phải lựa chọn tối ưu** cho hệ thống kho vận với ACID tuyệt đối. Mặc dù MongoDB hỗ trợ Multi-Document Transactions từ phiên bản 4.0, nhưng:
    1. Hiệu năng Transaction của MongoDB kém hơn đáng kể so với RDBMS chuyên biệt (PostgreSQL, Oracle).
    2. Mô hình quan hệ kho vận (hàng hóa ↔ đơn xuất nhập ↔ tồn kho ↔ nhà cung cấp) cực kỳ phức tạp với nhiều JOIN — MongoDB không tối ưu cho pattern này.
    3. Tính toán tồn kho nguyên tử (đảm bảo không âm kho) cần lock cấp Row, RDBMS làm tốt hơn.
  - *Đề xuất:* Dùng PostgreSQL (RDBMS) cho nghiệp vụ kho vận lõi. MongoDB có thể bổ trợ cho catalog sản phẩm linh hoạt (schema-less).

**Câu 20:** *(An/Ev)* Bảng so sánh 3 cơ sở dữ liệu NoSQL: Apache HBase, Apache Cassandra và MongoDB.
- **Trả lời:**

| Tiêu chí | Apache HBase | Apache Cassandra | MongoDB |
|---|---|---|---|
| **Mô hình lưu trữ** | Wide-Column (Column Family) theo Key | Wide-Column theo Partition Key + Clustering Key | Document (JSON/BSON), Schema linh hoạt |
| **Khả năng chịu lỗi & HA** | Master-Slave (HMaster có thể là SPOF dù có ZooKeeper HA) | Peer-to-Peer Masterless — **No SPOF**, tự động failover | Replica Set — Primary tự động failover sang Secondary |
| **Trường hợp sử dụng tối ưu** | Tích hợp chặt với Hadoop/Spark cho dữ liệu thưa thớt khổng lồ (hàng tỷ cột) | Ghi nhận streaming tốc độ cực cao 24/7 (IoT, Viễn thông, Log giao dịch) | Ứng dụng Web/App hiện đại, dữ liệu bán cấu trúc, Thương mại điện tử |
---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
- **Điểm đánh giá:** **10/10**
- **Nhận xét:** Bài làm thể hiện kỹ năng thực hành xuất sắc với MongoDB và Aggregation Pipeline. Lập luận phân tích về thiết kế Schema (Embedding vs Referencing), giới hạn 16MB BSON và so sánh 3 hệ NoSQL (HBase, Cassandra, MongoDB) rất sâu sắc và thực tế.

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** *Khi thực hiện một truy vấn Aggregation Pipeline phức tạp trên tập dữ liệu hàng chục triệu bản ghi trong MongoDB, hệ thống báo lỗi vượt quá giới hạn 100MB RAM (Exceeded memory limit for $group stage). Bạn sẽ xử lý lỗi này như thế nào?*
- **Trả lời:** *Chúng ta có 2 giải pháp xử lý: (1) Bổ sung tùy chọn `{ allowDiskUse: true }` vào câu lệnh `aggregate()` để cho phép MongoDB ghi dữ liệu tạm thời ra đĩa cứng khi vượt quá 100MB RAM; (2) Tối ưu hóa lại pipeline bằng cách đặt giai đoạn `$match` và `$project` lên đầu để lọc bỏ các trường dữ liệu thừa, kết hợp đánh chỉ mục (Index) trên các trường được lọc để giảm thiểu tối đa dung lượng nạp vào RAM.*

# BÁO CÁO BÀI TẬP BUỔI 12
**Môn học:** Big Data Storage
**Họ và tên sinh viên:** [Điền họ và tên]
**Mã số sinh viên (MSSV):** [Điền MSSV]
**Lớp/Nhóm:** [Điền Lớp/Nhóm]

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu 1:** *(R/U)* Định dạng dữ liệu JSON là gì? Giải thích tại sao MongoDB lại sử dụng định dạng BSON (Binary JSON) thay vì JSON thuần túy để lưu trữ dữ liệu dưới đĩa cứng.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 2:** *(R/U)* Phân biệt cơ chế thiết kế Schema trong MongoDB: Nhúng tài liệu (Embedding Documents) và Tham chiếu tài liệu (Referencing Documents). Nêu ưu điểm lớn nhất về mặt hiệu năng đọc của phương pháp Nhúng so với phép toán JOIN trong cơ sở dữ liệu quan hệ.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 3:** *(R/U)* Giải thích khái niệm "Schema-less" (Lược đồ linh hoạt) của MongoDB. Tính chất này mang lại lợi thế gì cho các doanh nghiệp khi cần thay đổi hoặc bổ sung thêm các thuộc tính sản phẩm mới trong quá trình kinh doanh?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 4:** *(R/U)* Trình bày nguyên lý hoạt động của đường ống tổng hợp (Aggregation Pipeline) trong MongoDB. Đầu ra của một giai đoạn (stage) đóng vai trò gì đối với giai đoạn tiếp theo trong đường ống?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

**Câu 5:** *(Ap)* Viết lệnh Docker để khởi chạy một container MongoDB bản 7.0 và đặt tên container là `mongodb_db`, cài đặt tài khoản quản trị tối cao là `mongo_admin` và mật khẩu là `mongo_secret_pass`.
- **Lệnh Docker:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 6:** *(Ap)* Viết lệnh để truy cập vào MongoDB Shell (`mongosh`) từ terminal của máy chủ vật lý sử dụng thông tin tài khoản đã thiết lập ở câu 5.
- **Lệnh Terminal:**
```bash
# Viết lệnh của bạn ở đây
```

**Câu 7:** *(Ap)* Viết lệnh trong `mongosh` để tạo và chuyển sang sử dụng một cơ sở dữ liệu mới tên là `company_sales`.
- **Lệnh mongosh:**
```javascript
// Viết lệnh của bạn ở đây
```

**Câu 8:** *(Ap)* Viết câu lệnh JavaScript trong `mongosh` để tạo một collection mới tên là `orders` và chèn vào 1 tài liệu (document) đơn hàng có thông tin được yêu cầu.
- **Câu lệnh mongosh:**
```javascript
// Viết câu lệnh của bạn ở đây
```

**Câu 9:** *(Ap)* Viết câu lệnh trong `mongosh` để tìm kiếm tất cả các tài liệu trong collection `orders` có trạng thái (`status`) là "COMPLETED".
- **Câu lệnh mongosh:**
```javascript
// Viết câu lệnh của bạn ở đây
```

**Câu 10:** *(Ap)* Viết câu lệnh sử dụng phương thức `updateOne()` để cập nhật trạng thái đơn hàng của đơn `ORD999` từ "COMPLETED" thành "SHIPPED".
- **Câu lệnh mongosh:**
```javascript
// Viết câu lệnh của bạn ở đây
```

**Câu 11:** *(Ap)* Viết một đường ống tổng hợp (Aggregation Pipeline) đơn giản gồm 1 giai đoạn `$match` để lọc ra các đơn hàng có trạng thái là "SHIPPED".
- **Câu lệnh mongosh:**
```javascript
// Viết câu lệnh của bạn ở đây
```

**Câu 12:** *(Ap)* Viết đường ống tổng hợp gồm giai đoạn `$unwind` để giải nén mảng `items` trong collection `orders` thành các tài liệu riêng lẻ.
- **Câu lệnh mongosh:**
```javascript
// Viết câu lệnh của bạn ở đây
```

**Câu 13:** *(Ap)* Hoàn thiện câu lệnh Aggregation Pipeline dưới đây để tính toán tổng doanh thu của từng khách hàng (gom nhóm theo `customer`, tính tổng số tiền bằng cách nhân `price * qty` của từng item).
- **Câu lệnh mongosh:**
```javascript
// Viết câu lệnh hoàn chỉnh của bạn ở đây
```

**Câu 14:** *(Ap)* Thêm vào đường ống ở câu 13 một giai đoạn `$sort` để sắp xếp danh sách khách hàng theo số tiền chi tiêu giảm dần.
- **Câu lệnh mongosh:**
```javascript
// Viết câu lệnh hoàn chỉnh của bạn ở đây
```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu 15:** *(An/Ev)* Phân tích sự đánh đổi (trade-off) về mặt hiệu năng và độ phức tạp khi cập nhật dữ liệu giữa thiết kế Nhúng (Embedding) và Tham chiếu (Referencing) trong MongoDB. Nếu thông tin địa chỉ của khách hàng thay đổi, việc sử dụng thiết kế Nhúng trong bảng hóa đơn sẽ gây ra những khó khăn gì?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 16:** *(An/Ev)* Giới hạn dung lượng tối đa của một tài liệu (document) BSON trong MongoDB là 16MB. Hãy chỉ ra rủi ro thiết kế hệ thống khi một lập trình viên quyết định nhúng toàn bộ danh sách lịch sử tương tác chăm sóc khách hàng trực tiếp vào trong tài liệu của khách hàng đó.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 17:** *(An/Ev)* So sánh sự khác nhau về mục tiêu và cơ chế hoạt động giữa "Replica Set" và "Sharding" trong MongoDB. Tại sao việc tăng số lượng node trong Replica Set không giúp tăng hiệu năng ghi?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 18:** *(An/Ev)* Tối ưu hóa truy vấn: Nếu đặt giai đoạn `$sort` lên trước giai đoạn `$match` trong đường ống trên 50 triệu đơn hàng, hiệu năng hệ thống sẽ bị ảnh hưởng như thế nào? Giải thích và đưa ra thứ tự sắp xếp tối ưu.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 19:** *(An/Ev)* Lập luận phản biện: Một doanh nghiệp muốn xây dựng hệ thống quản lý kho vận (Logistics) với các mối quan hệ phức tạp và yêu cầu tính nhất quán dữ liệu tuyệt đối (ACID) cho việc xuất nhập kho. Quyết định chọn MongoDB có thực sự là một lựa chọn khôn ngoan không? Tại sao?
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

**Câu 20:** *(An/Ev)* Hãy xây dựng một bảng tổng hợp so sánh 3 cơ sở dữ liệu NoSQL đã học trong chương: Apache HBase, Apache Cassandra và MongoDB dựa trên 3 tiêu chí: (1) Mô hình lưu trữ dữ liệu chính, (2) Khả năng chịu lỗi và tính sẵn sàng cao, (3) Trường hợp sử dụng tối ưu nhất.
- **Trả lời:** [Viết câu trả lời của bạn ở đây]

---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
[Dán đánh giá vào đây]

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi phản biện:** [Dán câu hỏi của AI]
  - **Trả lời:** [Viết câu trả lời của bạn]

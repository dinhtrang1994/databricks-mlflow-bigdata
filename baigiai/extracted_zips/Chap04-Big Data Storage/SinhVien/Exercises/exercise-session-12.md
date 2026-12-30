# BÀI TẬP BUỔI 12
## Chủ đề: Cơ sở dữ liệu hướng tài liệu (MongoDB) & So sánh các mô hình NoSQL

> **🎯 Hình thức kiểm tra trên lớp buổi này:** Demo thực hành viết câu lệnh Aggregation Pipeline trên MongoDB + Thảo luận so sánh trade-off giữa HBase, Cassandra và MongoDB cho các bài toán kinh tế thực tế.
> Bài tập này hướng dẫn sinh viên cách cài đặt và làm việc với hệ quản trị cơ sở dữ liệu hướng tài liệu (MongoDB), thực thi các câu lệnh truy vấn dữ liệu JSON/BSON và xây dựng đường ống tổng hợp dữ liệu (Aggregation Pipeline) để kết xuất các báo cáo kinh doanh.

### Mục tiêu học thuật
- **[CLO3]**: Giải thích được đặc điểm, phân loại và trường hợp sử dụng của hệ cơ sở dữ liệu hướng tài liệu MongoDB và so sánh được với các cơ sở dữ liệu NoSQL khác.
- **[CLO3]**: Xây dựng được các truy vấn tổng hợp dữ liệu sử dụng Aggregation Pipeline để thực hiện gom nhóm, tính toán doanh thu bán hàng.

### Dataset sử dụng trong buổi này
| Tên dataset | Cách tải | Mục đích |
|---|---|---|
| E-commerce Orders | Sinh viên sử dụng tập lệnh JavaScript để chèn tự động các tài liệu đơn hàng phức tạp vào MongoDB | Thực hành truy vấn, bóc tách mảng sản phẩm và tính toán tổng hợp doanh thu |

### Thiết lập môi trường
```bash
# Khởi động MongoDB Server bằng Docker
docker compose up -d
# Truy cập vào MongoDB Shell
docker exec -it mongodb_db mongosh -u mongo_admin -p mongo_secret_pass
```

### Cấu trúc thư mục làm việc
```
[Project root]/
├── docker-compose.yml    ← File cấu hình MongoDB
└── output/               ← Lưu kết quả báo cáo dạng JSON
```

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

1. *(R/U)* Định dạng dữ liệu JSON là gì? Giải thích tại sao MongoDB lại sử dụng định dạng BSON (Binary JSON) thay vì JSON thuần túy để lưu trữ dữ liệu dưới đĩa cứng.

2. *(R/U)* Phân biệt cơ chế thiết kế Schema trong MongoDB: Nhúng tài liệu (Embedding Documents) và Tham chiếu tài liệu (Referencing Documents). Nêu ưu điểm lớn nhất về mặt hiệu năng đọc của phương pháp Nhúng so với phép toán JOIN trong cơ sở dữ liệu quan hệ.

3. *(R/U)* Giải thích khái niệm "Schema-less" (Lược đồ linh hoạt) của MongoDB. Tính chất này mang lại lợi thế gì cho các doanh nghiệp khi cần thay đổi hoặc bổ sung thêm các thuộc tính sản phẩm mới trong quá trình kinh doanh?

4. *(R/U)* Trình bày nguyên lý hoạt động của đường ống tổng hợp (Aggregation Pipeline) trong MongoDB. Đầu ra của một giai đoạn (stage) đóng vai trò gì đối với giai đoạn tiếp theo trong đường ống?

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & PHÂN TÍCH TÌNH HUỐNG

5. *(Ap)* Viết lệnh Docker để khởi chạy một container MongoDB bản 7.0 và đặt tên container là `mongodb_db`, cài đặt tài khoản quản trị tối cao là `mongo_admin` và mật khẩu là `mongo_secret_pass`.

6. *(Ap)* Viết lệnh để truy cập vào MongoDB Shell (`mongosh`) từ terminal của máy chủ vật lý sử dụng thông tin tài khoản đã thiết lập ở câu 5.

7. *(Ap)* Viết lệnh trong `mongosh` để tạo và chuyển sang sử dụng một cơ sở dữ liệu mới tên là `company_sales`.

8. *(Ap)* Viết câu lệnh JavaScript trong `mongosh` để tạo một collection mới tên là `orders` và chèn vào 1 tài liệu (document) đơn hàng có thông tin:
   - `order_id`: "ORD999"
   - `customer`: "Pham Ngoc Anh"
   - `items`: Mảng gồm 2 sản phẩm (mỗi sản phẩm có `name`, `price`, `qty`)
   - `status`: "COMPLETED"

9. *(Ap)* Viết câu lệnh trong `mongosh` để tìm kiếm tất cả các tài liệu trong collection `orders` có trạng thái (`status`) là "COMPLETED".

10. *(Ap)* Viết câu lệnh sử dụng phương thức `updateOne()` để cập nhật trạng thái đơn hàng của đơn `ORD999` từ "COMPLETED" thành "SHIPPED".

11. *(Ap)* Viết một đường ống tổng hợp (Aggregation Pipeline) đơn giản gồm 1 giai đoạn `$match` để lọc ra các đơn hàng có trạng thái là "SHIPPED".

12. *(Ap)* Viết đường ống tổng hợp gồm giai đoạn `$unwind` để giải nén mảng `items` trong collection `orders` thành các tài liệu riêng lẻ.

13. *(Ap)* Hoàn thiện câu lệnh Aggregation Pipeline dưới đây để tính toán tổng doanh thu của từng khách hàng (gom nhóm theo `customer`, tính tổng số tiền bằng cách nhân `price * qty` của từng item):

    ```javascript
    db.orders.aggregate([
      // Giai đoạn 1: Giải nén mảng sản phẩm
      { $unwind: "$items" },
      // Giai đoạn 2: Gom nhóm và tính toán
      {
        $group: {
          _id: "$customer",
          // TODO: Viết phép tính tổng doanh thu (nhân price và qty của từng item rồi cộng lại)
          total_spent: { $sum: { $multiply: [___, ___] } }
        }
      }
    ]);
    ```

14. *(Ap)* Thêm vào đường ống ở câu 13 một giai đoạn `$sort` để sắp xếp danh sách khách hàng theo số tiền chi tiêu giảm dần.

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

15. *(An/Ev)* Phân tích sự đánh đổi (trade-off) về mặt hiệu năng và độ phức tạp khi cập nhật dữ liệu giữa thiết kế Nhúng (Embedding) và Tham chiếu (Referencing) trong MongoDB. Nếu thông tin địa chỉ của khách hàng thay đổi, việc sử dụng thiết kế Nhúng trong bảng hóa đơn sẽ gây ra những khó khăn gì cho lập trình viên?

16. *(An/Ev)* Giới hạn dung lượng tối đa của một tài liệu (document) BSON trong MongoDB là 16MB. Hãy chỉ ra rủi ro thiết kế hệ thống khi một lập trình viên quyết định nhúng toàn bộ danh sách lịch sử tương tác chăm sóc khách hàng (có thể lên tới hàng triệu dòng qua nhiều năm) trực tiếp vào trong tài liệu của khách hàng đó.

17. *(An/Ev)* So sánh sự khác nhau về mục tiêu và cơ chế hoạt động giữa "Replica Set" (Nhân bản để đảm bảo High Availability) và "Sharding" (Phân mảnh để đảm bảo Horizontal Scalability) trong MongoDB. Tại sao việc tăng số lượng node trong Replica Set không giúp tăng hiệu năng ghi của hệ thống khi vượt quá giới hạn phần cứng của node ghi chính (Primary)?

18. *(An/Ev)* Tình huống tối ưu hóa truy vấn: Một ứng dụng thương mại điện tử chạy truy vấn Aggregation Pipeline để thống kê doanh thu hàng ngày trên collection gồm 50 triệu đơn hàng. Nếu lập trình viên đặt giai đoạn `$sort` lên trước giai đoạn `$match` trong đường ống, hiệu năng hệ thống sẽ bị ảnh hưởng như thế nào? Hãy giải thích và đưa ra thứ tự sắp xếp các giai đoạn tối ưu.

19. *(An/Ev)* Lập luận phản biện: Một doanh nghiệp muốn xây dựng hệ thống quản lý kho vận (Logistics) với các mối quan hệ phức tạp và yêu cầu tính nhất quán dữ liệu tuyệt đối (ACID) cho việc xuất nhập kho. Hãy so sánh sự phù hợp của RDBMS truyền thống và MongoDB cho bài toán này. Quyết định chọn MongoDB có thực sự là một lựa chọn khôn ngoan không? Tại sao?

20. *(An/Ev)* Hãy xây dựng một bảng tổng hợp so sánh 3 cơ sở dữ liệu NoSQL đã học trong chương: Apache HBase, Apache Cassandra và MongoDB dựa trên 3 tiêu chí: (1) Mô hình lưu trữ dữ liệu chính, (2) Khả năng chịu lỗi và tính sẵn sàng cao, (3) Trường hợp sử dụng tối ưu nhất trong hoạt động kinh doanh của doanh nghiệp.

---

### Hướng dẫn tự chấm điểm (dùng AI)

Copy toàn bộ phần trả lời và mã code của bạn, gửi cho AI với prompt sau để nhận đánh giá chi tiết:

```
Tôi vừa hoàn thành bài tập buổi 12 môn Big Data với chủ đề "Cơ sở dữ liệu hướng tài liệu (MongoDB) & So sánh các mô hình NoSQL".
Hình thức kiểm tra trên lớp sẽ là Demo thực hành viết câu lệnh Aggregation Pipeline trên MongoDB + Thảo luận so sánh trade-off giữa HBase, Cassandra và MongoDB cho các bài toán kinh tế thực tế.

[Dán phần trả lời các câu hỏi và code chạy thực tế của bạn vào đây]

Hãy đánh giá bài làm của tôi theo các tiêu chí sau:
1. Hiểu biết chính xác về cấu trúc JSON/BSON và cơ chế thiết kế Schema (Embedding vs Referencing).
2. Code viết Aggregation Pipeline (sử dụng $match, $unwind, $group, $sort) có chính xác cú pháp MongoDB không.
3. Sự logic và thực tế trong việc so sánh ưu nhược điểm giữa HBase, Cassandra và MongoDB cho các bài toán kinh tế.

Cuối cùng, hãy đóng vai một CTO để đưa cho tôi 1 tình huống lỗi tràn bộ nhớ (100MB RAM limit) khi chạy Aggregation Pipeline và yêu cầu tôi đề xuất giải pháp xử lý ngay lập tức.
```

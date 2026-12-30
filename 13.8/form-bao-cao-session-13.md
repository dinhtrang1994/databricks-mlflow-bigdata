# BÁO CÁO BÀI TẬP BUỔI 13
**Môn học:** Big Data
**Họ và tên sinh viên:** [Điền họ và tên]
**Mã số sinh viên (MSSV):** [Điền MSSV]
**Lớp/Nhóm:** [Điền Lớp/Nhóm]

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu hỏi 1:** *(R/U)* Giải thích khái niệm Data Lakehouse. Tại sao nói nó là sự kết hợp tối ưu giữa Data Warehouse và Data Lake về cả mặt công nghệ lẫn chi phí?

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 2:** *(R/U)* Delta Lake là gì? Nêu vai trò của Delta Lake trong việc hỗ trợ các tính năng ACID (Atomicity, Consistency, Isolation, Durability) trên một hồ dữ liệu (Data Lake) chứa các định dạng tệp thô như Parquet.

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 3:** *(R/U)* Phân biệt cơ chế hoạt động của ba loại hình: Data Warehouse (OLAP), Data Lake (Schema-on-read) và Data Lakehouse. Nêu 1 ví dụ cụ thể cho mỗi loại trong một doanh nghiệp bán lẻ lớn như WinMart.

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 4:** *(R/U)* Cluster trong Databricks đóng vai trò gì? Tại sao trong bản Databricks Community Edition, cluster của bạn tự động bị tắt (Terminated) sau một khoảng thời gian nhàn rỗi (idle) và điều này ảnh hưởng gì đến các dữ liệu tạm thời?

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & TRUY VẤN SPARK SQL

**Câu hỏi 5:** *(Ap)* Trình bày các bước đăng ký tài khoản Databricks Community Edition (bản miễn phí). Chụp ảnh giao diện chính sau khi đăng nhập thành công hiển thị rõ email cá nhân của bạn ở góc màn hình.

**Hình ảnh minh chứng:**
[Dán ảnh chụp màn hình của bạn vào đây]

---

**Câu hỏi 6:** *(Ap)* Chụp ảnh màn hình mục **Compute** hiển thị một cụm máy chủ Spark (Cluster) đã được tạo thành công và đang ở trạng thái **Running** (Active).

**Hình ảnh minh chứng:**
[Dán ảnh chụp màn hình của bạn vào đây]

---

**Câu hỏi 7:** *(Ap)* Hãy mô tả các bước để tải tệp `ecommerce_sales_data.csv` từ máy tính cá nhân lên hệ thống file DBFS (Databricks File System) của Databricks.

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 8:** *(Ap)* Viết câu lệnh Spark SQL để tạo một bảng tạm (Temporary View) tên là `sales_temp` dựa trên tệp `ecommerce_sales_data.csv` đã tải lên DBFS tại đường dẫn `/FileStore/tables/ecommerce_sales_data.csv`.

**Code Spark SQL:**
```sql
-- Viết code của bạn ở đây
```

---

**Câu hỏi 9:** *(Ap)* Viết câu lệnh Spark SQL hiển thị 5 dòng đầu tiên và cấu trúc dữ liệu (Schema) của bảng tạm `sales_temp`.

**Code Spark SQL và Output:**
```sql
-- Viết code của bạn ở đây
```

---

**Câu hỏi 10:** *(Ap)* Viết câu lệnh Spark SQL để tính tổng số dòng của bảng `sales_temp`. So sánh kết quả đếm này với số dòng thực tế trong tệp CSV gốc.

**Code Spark SQL và Output:**
```sql
-- Viết code của bạn ở đây
```

---

**Câu hỏi 11:** *(Ap)* Viết câu lệnh Spark SQL để lọc ra tất cả các giao dịch thành công (cột `status` bằng 'Completed') thuộc danh mục sản phẩm 'Electronics' (Electronics) và hiển thị 10 giao dịch đầu tiên.

**Code Spark SQL và Output:**
```sql
-- Viết code của bạn ở đây
```

---

**Câu hỏi 12:** *(Ap)* Viết câu lệnh Spark SQL để tính tổng doanh thu (`TotalRevenue` = số lượng * đơn giá) thu được từ các đơn hàng thành công (`status` = 'Completed') theo từng vùng (`region`).

**Code Spark SQL và Output:**
```sql
-- Viết code của bạn ở đây
```

---

**Câu hỏi 13:** *(Ap)* Viết câu lệnh Spark SQL để đếm số lượng giao dịch thành công (`status` = 'Completed') và tổng số lượng sản phẩm bán ra (`TotalQuantity`) theo từng danh mục sản phẩm (`product_category`). Sắp xếp kết quả theo tổng số lượng bán ra giảm dần.

**Code Spark SQL và Output:**
```sql
-- Viết code của bạn ở đây
```

---

**Câu hỏi 14:** *(Ap)* Viết câu lệnh Spark SQL để tìm ra các khách hàng (`user_id`) đã mua hàng nhiều hơn 3 lần (không phân biệt trạng thái đơn hàng) và tính tổng số tiền họ đã chi tiêu.

**Code Spark SQL và Output:**
```sql
-- Viết code của bạn ở đây
```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu hỏi 15:** *(An/Ev)* Hãy vẽ một biểu đồ hình cột (Bar Chart) trực quan hóa tổng doanh thu theo từng vùng miền dựa trên kết quả của câu 12. Chụp ảnh màn hình biểu đồ và nhận xét xem vùng miền nào đang đóng góp doanh thu lớn nhất cho doanh nghiệp.

**Trả lời và ảnh chụp biểu đồ:**
[Chèn ảnh và câu trả lời của bạn ở đây]

---

**Câu hỏi 16:** *(An/Ev)* Phân tích ý nghĩa của việc suy luận cấu trúc dữ liệu tự động (`inferSchema = true`) khi đọc tệp CSV trong Spark SQL. Điều gì sẽ xảy ra về mặt hiệu năng và tính chính xác nếu dữ liệu thực tế ở cột `price` bị lẫn các dòng chứa ký tự chữ (như "N/A" hoặc "Free")?

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 17:** *(An/Ev)* Một sinh viên nhận định: "Vì Databricks Community Edition là miễn phí, doanh nghiệp nhỏ có thể dùng nó để xây dựng hệ thống báo cáo kinh doanh tự động hàng ngày thay vì mua bản trả phí của AWS hay Azure." Bạn đồng ý hay phản đối nhận định này? Hãy chỉ ra các giới hạn của phiên bản Community Edition để bác bỏ hoặc bảo vệ lập luận trên.

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 18:** *(An/Ev)* Hãy chỉ ra điểm khác biệt cốt lõi về mặt hiệu năng khi thực hiện phép lọc dữ liệu (`WHERE`) trên cột đã được phân vùng (Partitioned column) so với cột thông thường trong Spark SQL.

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 19:** *(An/Ev)* Đối với một doanh nghiệp TMĐT lớn tại Việt Nam có hàng triệu giao dịch mỗi ngày (như Shopee), cấu trúc đơn hàng thường được lưu ở dạng JSON lồng nhau phức tạp (bán cấu trúc). Hãy giải thích tại sao việc sử dụng Spark SQL lại thuận tiện hơn RDBMS truyền thống trong việc phân tích các trường thông tin lồng nhau này.

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 20:** *(An/Ev)* Đánh giá tình huống kinh doanh: Một chuỗi bán lẻ thời trang đang gặp khó khăn trong việc quản lý dữ liệu bán hàng. Họ muốn tích hợp dữ liệu từ 3 nguồn: (1) CSDL giao dịch khách hàng RDBMS, (2) Log clickstream trên web (bán cấu trúc), (3) Bình luận hình ảnh từ mạng xã hội (phi cấu trúc). Hãy tư vấn cho họ lựa chọn giữa Data Warehouse, Data Lake hay Data Lakehouse để tối ưu chi phí và hiệu quả phân tích dài hạn.

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
[Dán đánh giá vào đây]

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi 1:** [Dán câu hỏi của AI]
  - **Trả lời:** [Viết câu trả lời của bạn]
- **Câu hỏi 2:** [Dán câu hỏi của AI]
  - **Trả lời:** [Viết câu trả lời của bạn]

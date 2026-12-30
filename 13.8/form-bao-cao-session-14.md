# BÁO CÁO BÀI TẬP BUỔI 14
**Môn học:** Big Data
**Họ và tên sinh viên:** [Điền họ và tên]
**Mã số sinh viên (MSSV):** [Điền MSSV]
**Lớp/Nhóm:** [Điền Lớp/Nhóm]

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu hỏi 1:** *(R/U)* So sánh sự khác biệt cốt lõi giữa Pandas DataFrame và PySpark DataFrame về mặt quản lý bộ nhớ RAM và khả năng mở rộng (Scalability). Khi nào bạn bắt buộc phải dùng PySpark thay vì Pandas?

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 2:** *(R/U)* Giải thích cơ chế Đánh giá trì hoãn (Lazy Evaluation) trong Apache Spark. Kể tên 3 hàm thuộc nhóm Transformations và 3 hàm thuộc nhóm Actions trong PySpark DataFrame API.

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 3:** *(R/U)* Tại sao trong lập trình PySpark ta nên hạn chế tối đa việc lạm dụng hàm `.toPandas()` hoặc các thao tác thu thập toàn bộ dữ liệu về Driver Node như `.collect()`? Những tác vụ này có thể gây ra lỗi nghiêm trọng nào cho hệ thống?

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 4:** *(R/U)* Khi xử lý các dòng dữ liệu bị thiếu (Null/NaN) trong PySpark, hãy phân biệt ý nghĩa và trường hợp sử dụng của hàm `df.na.drop()` và `df.na.fill()`.

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & BIẾN ĐỔI PYSPARK

**Câu hỏi 5:** *(Ap)* Viết đoạn code khởi tạo SparkSession trên Databricks và đọc tệp dữ liệu `ecommerce_sales_data.csv` từ DBFS vào một DataFrame tên là `df`. Đảm bảo bật tính năng tự suy luận schema và hàng đầu tiên làm tiêu đề.

**Code PySpark:**
```python
# Viết code của bạn ở đây
```

---

**Câu hỏi 6:** *(Ap)* Viết đoạn code PySpark để in ra danh sách các cột cùng kiểu dữ liệu tương ứng của DataFrame `df` (Schema).

**Code PySpark và Output:**
```python
# Viết code của bạn ở đây
```

---

**Câu hỏi 7:** *(Ap)* Viết đoạn code PySpark để lọc ra các giao dịch thành công (cột `status` bằng 'Completed') có số lượng (`quantity`) lớn hơn hoặc bằng 3.

**Code PySpark và Output:**
```python
# Viết code của bạn ở đây
```

---

**Câu hỏi 8:** *(Ap)* Viết đoạn code PySpark để chọn ra các cột `transaction_id`, `product_category`, `price` từ DataFrame và đổi tên cột `price` thành `unit_price`.

**Code PySpark và Output:**
```python
# Viết code của bạn ở đây
```

---

**Câu hỏi 9:** *(Ap)* Viết đoạn code PySpark để thêm một cột mới tên là `TotalAmount` tính bằng cách nhân cột `quantity` với cột `price`.

**Code PySpark và Output:**
```python
# Viết code của bạn ở đây
```

---

**Câu hỏi 10:** *(Ap)* Viết đoạn code PySpark thực hiện đếm số dòng dữ liệu bị thiếu (Null) ở từng cột của DataFrame `df`.

**Code PySpark và Output:**
```python
# Viết code của bạn ở đây
```

---

**Câu hỏi 11:** *(Ap)* Viết đoạn code PySpark để thay thế tất cả các giá trị Null ở cột `status` thành chuỗi "Unknown", và loại bỏ hoàn toàn các dòng bị thiếu dữ liệu ở cột `user_id`.

**Code PySpark và Output:**
```python
# Viết code của bạn ở đây
```

---

**Câu hỏi 12:** *(Ap)* Viết đoạn code PySpark thực hiện việc tính tổng doanh thu (sử dụng cột tự tính `TotalAmount`) theo từng danh mục sản phẩm (`product_category`). Điền giá trị `0` cho các ô bị thiếu (Null) ở cột tổng doanh thu vừa tính.

**Code PySpark và Output:**
```python
# Viết code của bạn ở đây
```

---

**Câu hỏi 13:** *(Ap)* Chụp ảnh màn hình các dòng lệnh biến đổi dữ liệu PySpark chạy thành công trên Databricks Notebook, hiển thị rõ kết quả hiển thị (Output) của DataFrame sau khi biến đổi.

**Hình ảnh minh chứng:**
[Dán ảnh chụp màn hình của bạn vào đây]

---

**Câu hỏi 14:** *(Ap)* Hãy trình bày các bước tạo và cấu hình một Dashboard tương tác trực quan ngay trên Databricks Notebook. Chụp ảnh màn hình Dashboard hoàn thiện chứa ít nhất 1 biểu đồ doanh thu theo thời gian và 1 biểu đồ cơ cấu sản phẩm.

**Hình ảnh minh chứng Dashboard:**
[Dán ảnh chụp màn hình của bạn vào đây]

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu hỏi 15:** *(An/Ev)* Từ các biểu đồ đã vẽ trên Dashboard của bạn ở câu 14, hãy viết một đoạn phân tích ngắn (khoảng 150 từ) chỉ ra danh mục sản phẩm nào đang mang lại doanh thu cao nhất và sự biến động doanh số theo thời gian của danh mục này.

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 16:** *(An/Ev)* Giải thích hiện tượng xáo trộn dữ liệu (Data Shuffling) qua mạng lưới khi thực hiện phép toán JOIN hoặc GROUP BY giữa hai bảng dữ liệu lớn trong cụm máy chủ Spark. Tại sao shuffling lại là tác vụ tốn kém nhất về mặt hiệu năng?

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 17:** *(An/Ev)* Trình bày giải pháp Broadcast Hash Join trong Spark SQL. Tại sao cơ chế này lại giúp tối ưu hóa hiệu năng vượt trội cho phép JOIN khi một trong hai bảng có dung lượng rất nhỏ (dưới 10MB)?

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 18:** *(An/Ev)* Một doanh nghiệp muốn xây dựng một hệ thống báo cáo dashboard cập nhật dữ liệu bán hàng mỗi 5 phút một lần để Ban giám đốc theo dõi. Hãy so sánh việc tự viết code Python (sử dụng Matplotlib/Seaborn) vẽ biểu đồ rồi gửi email tự động với việc sử dụng tính năng Dashboard tích hợp sẵn trên Databricks Notebook. Đưa ra lập luận giúp doanh nghiệp chọn giải pháp tối ưu.

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 19:** *(An/Ev)* Phân tích rủi ro khi ép kiểu dữ liệu (cast) trong PySpark. Nếu cột `price` được lưu dưới dạng String có lẫn các ký tự đặc biệt như dấu phẩy hoặc ký hiệu tiền tệ (ví dụ: "$1,200"), việc chạy lệnh `.cast("double")` trực tiếp sẽ trả về kết quả thế nào và đề xuất giải pháp xử lý triệt để.

**Trả lời:**
[Viết câu trả lời của bạn ở đây]

---

**Câu hỏi 20:** *(An/Ev)* Giải thích cơ chế chịu lỗi (Fault Tolerance) của Apache Spark. Khi một node worker trong cụm máy chủ bị chết đột ngột khi đang thực hiện các bước trong quy trình biến đổi DataFrame lớn, Spark sẽ khôi phục và tiếp tục tính toán như thế nào dựa trên DAG (Directed Acyclic Graph)?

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

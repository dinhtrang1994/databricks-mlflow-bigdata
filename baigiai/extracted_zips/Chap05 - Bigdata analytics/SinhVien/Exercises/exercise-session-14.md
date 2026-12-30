# BÀI TẬP BUỔI 14
## Chủ đề: Lập trình PySpark DataFrame & Trực quan hóa dữ liệu lớn

> **🎯 Hình thức kiểm tra trên lớp buổi này:** Đánh giá chéo bài tập thực hành nhóm + Vấn đáp cá nhân về các câu lệnh biến đổi dữ liệu PySpark và khả năng giải thích biểu đồ Dashboard.
> Bài tập này giúp sinh viên làm quen với lập trình PySpark DataFrame, các kỹ thuật làm sạch dữ liệu lớn và xây dựng Dashboard trực quan hóa kết quả kinh doanh.

### Mục tiêu học thuật
- **[CLO3]**: Phân biệt được sự khác biệt về mặt kiến trúc và hiệu năng giữa Pandas DataFrame và PySpark DataFrame.
- **[CLO3]**: Viết mã lệnh PySpark để đọc, lọc, làm sạch, và biến đổi dữ liệu lớn.
- **[CLO3]**: Thiết kế và cấu hình Dashboard tương tác trực tiếp trên Databricks Notebook.

### Dataset sử dụng trong buổi này
| Tên dataset | Cách tải | Mục đích |
|---|---|---|
| Ecommerce Sales Data | Sử dụng tệp `ecommerce_sales_data.csv` có sẵn trong thư mục dự án để upload lên DBFS | Thực hành biến đổi dữ liệu PySpark, xử lý Null, và xây dựng Dashboard báo cáo |

### Cấu trúc thư mục làm việc
Dữ liệu được nạp vào Spark Session trên Databricks từ đường dẫn DBFS: `/FileStore/tables/ecommerce_sales_data.csv`.

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

1. *(R/U)* So sánh sự khác biệt cốt lõi giữa Pandas DataFrame và PySpark DataFrame về mặt quản lý bộ nhớ RAM và khả năng mở rộng (Scalability). Khi nào bạn bắt buộc phải dùng PySpark thay vì Pandas?

2. *(R/U)* Giải thích cơ chế Đánh giá trì hoãn (Lazy Evaluation) trong Apache Spark. Kể tên 3 hàm thuộc nhóm Transformations và 3 hàm thuộc nhóm Actions trong PySpark DataFrame API.

3. *(R/U)* Tại sao trong lập trình PySpark ta nên hạn chế tối đa việc lạm dụng hàm `.toPandas()` hoặc các thao tác thu thập toàn bộ dữ liệu về Driver Node như `.collect()`? Những tác vụ này có thể gây ra lỗi nghiêm trọng nào cho hệ thống?

4. *(R/U)* Khi xử lý các dòng dữ liệu bị thiếu (Null/NaN) trong PySpark, hãy phân biệt ý nghĩa và trường hợp sử dụng của hàm `df.na.drop()` và `df.na.fill()`.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & BIẾN ĐỔI PYSPARK

5. *(Ap)* Viết đoạn code khởi tạo SparkSession trên Databricks và đọc tệp dữ liệu `ecommerce_sales_data.csv` từ DBFS vào một DataFrame tên là `df`. Đảm bảo bật tính năng tự suy luận schema và hàng đầu tiên làm tiêu đề.

   *Starter Template:*
   ```python
   from pyspark.sql import SparkSession

   spark = SparkSession.builder.appName("EcomAnalysis").getOrCreate()

   # TODO: Đọc file CSV từ DBFS
   df = spark.read.csv("___", header=___, inferSchema=___)
   df.show(5)
   ```

6. *(Ap)* Viết đoạn code PySpark để in ra danh sách các cột cùng kiểu dữ liệu tương ứng của DataFrame `df` (Schema).

7. *(Ap)* Viết đoạn code PySpark để lọc ra các giao dịch thành công (cột `status` bằng 'Completed') có số lượng (`quantity`) lớn hơn hoặc bằng 3.

   *Starter Template:*
   ```python
   # TODO: Lọc dữ liệu
   df_filtered = df.filter((df["___"] == "___") & (df["___"] >= ___))
   df_filtered.show(5)
   ```

8. *(Ap)* Viết đoạn code PySpark để chọn ra các cột `transaction_id`, `product_category`, `price` từ DataFrame và đổi tên cột `price` thành `unit_price`.

   *Starter Template:*
   ```python
   # TODO: Chọn cột và đổi tên
   df_selected = df.select("transaction_id", "product_category", df["price"].alias("unit_price"))
   df_selected.show(5)
   ```

9. *(Ap)* Viết đoạn code PySpark để thêm một cột mới tên là `TotalAmount` tính bằng cách nhân cột `quantity` với cột `price`.

   *Starter Template:*
   ```python
   # TODO: Thêm cột mới
   df_amount = df.withColumn("TotalAmount", df["___"] * df["___"])
   df_amount.show(5)
   ```

10. *(Ap)* Viết đoạn code PySpark thực hiện đếm số dòng dữ liệu bị thiếu (Null) ở từng cột của DataFrame `df`.

11. *(Ap)* Viết đoạn code PySpark để thay thế tất cả các giá trị Null ở cột `status` thành chuỗi "Unknown", và loại bỏ hoàn toàn các dòng bị thiếu dữ liệu ở cột `user_id`.

    *Starter Template:*
    ```python
    # TODO: Thay thế giá trị Null ở cột status
    df_filled = df.fillna({"status": "___"})

    # TODO: Loại bỏ dòng bị Null ở cột user_id
    df_clean = df_filled.na.drop(subset=["___"])
    ```

12. *(Ap)* Viết đoạn code PySpark thực hiện việc tính tổng doanh thu (sử dụng cột tự tính `TotalAmount`) theo từng danh mục sản phẩm (`product_category`). Điền giá trị `0` cho các ô bị thiếu (Null) ở cột tổng doanh thu vừa tính.

    *Starter Template:*
    ```python
    from pyspark.sql import functions as F

    # TODO: Tính tổng doanh thu theo category
    df_grouped = df.withColumn("TotalAmount", df["quantity"] * df["price"]) \
                   .groupBy("product_category") \
                   .agg(F.sum("TotalAmount").alias("RevenueByCategory"))

    # TODO: Điền giá trị 0 cho Null
    df_final = df_grouped.fillna({"RevenueByCategory": ___})
    df_final.show()
    ```

13. *(Ap)* Chụp ảnh màn hình các dòng lệnh biến đổi dữ liệu PySpark chạy thành công trên Databricks Notebook, hiển thị rõ kết quả hiển thị (Output) của DataFrame sau khi biến đổi.

14. *(Ap)* Hãy trình bày các bước tạo và cấu hình một Dashboard tương tác trực quan ngay trên Databricks Notebook. Chụp ảnh màn hình Dashboard hoàn thiện chứa ít nhất 1 biểu đồ doanh thu theo thời gian và 1 biểu đồ cơ cấu sản phẩm.

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

15. *(An/Ev)* Từ các biểu đồ đã vẽ trên Dashboard của bạn ở câu 14, hãy viết một đoạn phân tích ngắn (khoảng 150 từ) chỉ ra danh mục sản phẩm nào đang mang lại doanh thu cao nhất và sự biến động doanh số theo thời gian của danh mục này.

16. *(An/Ev)* Giải thích hiện tượng xáo trộn dữ liệu (Data Shuffling) qua mạng lưới khi thực hiện phép toán JOIN hoặc GROUP BY giữa hai bảng dữ liệu lớn trong cụm máy chủ Spark. Tại sao shuffling lại là tác vụ tốn kém nhất về mặt hiệu năng?

17. *(An/Ev)* Trình bày giải pháp Broadcast Hash Join trong Spark SQL. Tại sao cơ chế này lại giúp tối ưu hóa hiệu năng vượt trội cho phép JOIN khi một trong hai bảng có dung lượng rất nhỏ (dưới 10MB)?

18. *(An/Ev)* Một doanh nghiệp muốn xây dựng một hệ thống báo cáo dashboard cập nhật dữ liệu bán hàng mỗi 5 phút một lần để Ban giám đốc theo dõi. Hãy so sánh việc tự viết code Python (sử dụng Matplotlib/Seaborn) vẽ biểu đồ rồi gửi email tự động với việc sử dụng tính năng Dashboard tích hợp sẵn trên Databricks Notebook. Đưa ra lập luận giúp doanh nghiệp chọn giải pháp tối ưu.

19. *(An/Ev)* Phân tích rủi ro khi ép kiểu dữ liệu (cast) trong PySpark. Nếu cột `price` được lưu dưới dạng String có lẫn các ký tự đặc biệt như dấu phẩy hoặc ký hiệu tiền tệ (ví dụ: "$1,200"), việc chạy lệnh `.cast("double")` trực tiếp sẽ trả về kết quả thế nào và đề xuất giải pháp xử lý triệt để.

20. *(An/Ev)* Giải thích cơ chế chịu lỗi (Fault Tolerance) của Apache Spark. Khi một node worker trong cụm máy chủ bị chết đột ngột khi đang thực hiện các bước trong quy trình biến đổi DataFrame lớn, Spark sẽ khôi phục và tiếp tục tính toán như thế nào dựa trên DAG (Directed Acyclic Graph)?

---

### Hướng dẫn tự chấm điểm (dùng AI)

Copy toàn bộ code và kết quả của bạn, paste vào AI với prompt sau:

```
Tôi vừa hoàn thành bài tập buổi 14 môn Big Data với chủ đề Lập trình PySpark DataFrame & Trực quan hóa dữ liệu lớn.
Hình thức kiểm tra trên lớp sẽ là: Đánh giá chéo bài tập thực hành nhóm + Vấn đáp cá nhân về các câu lệnh biến đổi dữ liệu PySpark và khả năng giải thích biểu đồ Dashboard.

[Dán code và output của bạn vào đây]

Hãy đánh giá bài làm của tôi theo các tiêu chí sau:
1. Tính chính xác của các đoạn code PySpark DataFrame API (lọc, chọn, đổi tên, tính toán, xử lý Null).
2. Sự logic và chính xác khi phân tích hiệu năng Spark (Lazy Evaluation, Shuffling, Broadcast Join) ở Phần 3.
3. Kỹ năng phân tích insights kinh doanh từ Dashboard.

Cuối cùng, đặt cho tôi 2 câu hỏi vấn đáp mà bạn cho rằng giảng viên sẽ hỏi nếu nhìn vào bài làm này.
```

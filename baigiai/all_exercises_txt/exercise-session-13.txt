# BÀI TẬP BUỔI 13
## Chủ đề: Phân tích dữ liệu trên Cloud với Databricks & Spark SQL

> **🎯 Hình thức kiểm tra trên lớp buổi này:** Kiểm tra tài khoản Databricks đã tạo + Demo trực tiếp việc upload dữ liệu lên DBFS và viết ít nhất 3 câu lệnh Spark SQL truy vấn kết quả doanh thu/khách hàng từ dataset thực tế.
> Bài tập này giúp sinh viên rèn luyện kỹ năng thao tác trên Databricks, sử dụng Spark SQL để xử lý dữ liệu và trực quan hóa kết quả kinh doanh.

### Mục tiêu học thuật
- **[CLO3]**: Giải thích được khái niệm và lợi ích kinh tế của kiến trúc Data Lakehouse.
- **[CLO3]**: Đăng ký và sử dụng thành thạo Databricks Community Edition để tạo Cluster, upload file lên DBFS, và viết câu lệnh Spark SQL truy vấn.
- **[CLO3]**: Trực quan hóa dữ liệu trực tiếp trên Databricks Notebook.

### Dataset sử dụng trong buổi này
| Tên dataset | Cách tải | Mục đích |
|---|---|---|
| Ecommerce Sales Data | Sử dụng tệp `ecommerce_sales_data.csv` có sẵn trong thư mục dự án để upload lên DBFS | Thực hành tạo bảng, truy vấn lọc, gom nhóm, tính tổng doanh thu và vẽ biểu đồ |

### Cấu trúc thư mục làm việc
Sinh viên tải tệp lên Databricks theo đường dẫn DBFS mặc định: `/FileStore/tables/ecommerce_sales_data.csv`.

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

1. *(R/U)* Giải thích khái niệm Data Lakehouse. Tại sao nói nó là sự kết hợp tối ưu giữa Data Warehouse và Data Lake về cả mặt công nghệ lẫn chi phí?

2. *(R/U)* Delta Lake là gì? Nêu vai trò của Delta Lake trong việc hỗ trợ các tính năng ACID (Atomicity, Consistency, Isolation, Durability) trên một hồ dữ liệu (Data Lake) chứa các định dạng tệp thô như Parquet.

3. *(R/U)* Phân biệt cơ chế hoạt động của ba loại hình: Data Warehouse (OLAP), Data Lake (Schema-on-read) và Data Lakehouse. Nêu 1 ví dụ cụ thể cho mỗi loại trong một doanh nghiệp bán lẻ lớn như WinMart.

4. *(R/U)* Cluster trong Databricks đóng vai trò gì? Tại sao trong bản Databricks Community Edition, cluster của bạn tự động bị tắt (Terminated) sau một khoảng thời gian nhàn rỗi (idle) và điều này ảnh hưởng gì đến các dữ liệu tạm thời?

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & TRUY VẤN SPARK SQL

5. *(Ap)* Trình bày các bước đăng ký tài khoản Databricks Community Edition (bản miễn phí). Chụp ảnh giao diện chính sau khi đăng nhập thành công hiển thị rõ email cá nhân của bạn ở góc màn hình.

6. *(Ap)* Chụp ảnh màn hình mục **Compute** hiển thị một cụm máy chủ Spark (Cluster) đã được tạo thành công và đang ở trạng thái **Running** (Active).

7. *(Ap)* Hãy mô tả các bước để tải tệp `ecommerce_sales_data.csv` từ máy tính cá nhân lên hệ thống file DBFS (Databricks File System) của Databricks.

8. *(Ap)* Viết câu lệnh Spark SQL để tạo một bảng tạm (Temporary View) tên là `sales_temp` dựa trên tệp `ecommerce_sales_data.csv` đã tải lên DBFS tại đường dẫn `/FileStore/tables/ecommerce_sales_data.csv`.

   *Starter Template:*
   ```sql
   CREATE TEMPORARY VIEW sales_temp
   USING csv
   OPTIONS (
     path "/FileStore/tables/ecommerce_sales_data.csv",
     header "true",
     inferSchema "true"
   );
   ```

9. *(Ap)* Viết câu lệnh Spark SQL hiển thị 5 dòng đầu tiên và cấu trúc dữ liệu (Schema) của bảng tạm `sales_temp`.

   *Starter Template:*
   ```sql
   -- TODO: Viết lệnh hiển thị 5 dòng
   SELECT * FROM ___ LIMIT ___;
   ```

10. *(Ap)* Viết câu lệnh Spark SQL để tính tổng số dòng của bảng `sales_temp`. So sánh kết quả đếm này với số dòng thực tế trong tệp CSV gốc.

11. *(Ap)* Viết câu lệnh Spark SQL để lọc ra tất cả các giao dịch thành công (cột `status` bằng 'Completed') thuộc danh mục sản phẩm 'Electronics' (Electronics) và hiển thị 10 giao dịch đầu tiên.

    *Starter Template:*
    ```sql
    SELECT * 
    FROM sales_temp 
    WHERE status = '___' AND product_category = '___'
    LIMIT 10;
    ```

12. *(Ap)* Viết câu lệnh Spark SQL để tính tổng doanh thu (`TotalRevenue` = số lượng * đơn giá) thu được từ các đơn hàng thành công (`status` = 'Completed') theo từng vùng (`region`).

    *Starter Template:*
    ```sql
    SELECT 
        region, 
        SUM(quantity * price) as TotalRevenue
    FROM sales_temp
    WHERE status = '___'
    GROUP BY ___;
    ```

13. *(Ap)* Viết câu lệnh Spark SQL để đếm số lượng giao dịch thành công (`status` = 'Completed') và tổng số lượng sản phẩm bán ra (`TotalQuantity`) theo từng danh mục sản phẩm (`product_category`). Sắp xếp kết quả theo tổng số lượng bán ra giảm dần.

14. *(Ap)* Viết câu lệnh Spark SQL để tìm ra các khách hàng (`user_id`) đã mua hàng nhiều hơn 3 lần (không phân biệt trạng thái đơn hàng) và tính tổng số tiền họ đã chi tiêu.

    *Starter Template:*
    ```sql
    SELECT 
        user_id,
        COUNT(transaction_id) as OrderCount,
        SUM(quantity * price) as TotalSpent
    FROM sales_temp
    GROUP BY ___
    HAVING COUNT(transaction_id) > ___
    ORDER BY TotalSpent DESC;
    ```

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

15. *(An/Ev)* Hãy vẽ một biểu đồ hình cột (Bar Chart) trực quan hóa tổng doanh thu theo từng vùng miền dựa trên kết quả của câu 12 (thực hiện bằng nút **+ Add Visualization** trên Databricks Notebook). Chụp ảnh màn hình biểu đồ và nhận xét xem vùng miền nào đang đóng góp doanh thu lớn nhất cho doanh nghiệp.

16. *(An/Ev)* Phân tích ý nghĩa của việc suy luận cấu trúc dữ liệu tự động (`inferSchema = true`) khi đọc tệp CSV trong Spark SQL. Điều gì sẽ xảy ra về mặt hiệu năng và tính chính xác nếu dữ liệu thực tế ở cột `price` bị lẫn các dòng chứa ký tự chữ (như "N/A" hoặc "Free")?

17. *(An/Ev)* Một sinh viên nhận định: "Vì Databricks Community Edition là miễn phí, doanh nghiệp nhỏ có thể dùng nó để xây dựng hệ thống báo cáo kinh doanh tự động hàng ngày thay vì mua bản trả phí của AWS hay Azure." Bạn đồng ý hay phản đối nhận định này? Hãy chỉ ra các giới hạn của phiên bản Community Edition để bác bỏ hoặc bảo vệ lập luận trên.

18. *(An/Ev)* Hãy chỉ ra điểm khác biệt cốt lõi về mặt hiệu năng khi thực hiện phép lọc dữ liệu (`WHERE`) trên cột đã được phân vùng (Partitioned column) so với cột thông thường trong Spark SQL.

19. *(An/Ev)* Đối với một doanh nghiệp TMĐT lớn tại Việt Nam có hàng triệu giao dịch mỗi ngày (như Shopee), cấu trúc đơn hàng thường được lưu ở dạng JSON lồng nhau phức tạp (bán cấu trúc). Hãy giải thích tại sao việc sử dụng Spark SQL lại thuận tiện hơn RDBMS truyền thống trong việc phân tích các trường thông tin lồng nhau này.

20. *(An/Ev)* Đánh giá tình huống kinh doanh: Một chuỗi bán lẻ thời trang đang gặp khó khăn trong việc quản lý dữ liệu bán hàng. Họ muốn tích hợp dữ liệu từ 3 nguồn: (1) CSDL giao dịch khách hàng RDBMS, (2) Log clickstream trên web (bán cấu trúc), (3) Bình luận hình ảnh từ mạng xã hội (phi cấu trúc). Hãy tư vấn cho họ lựa chọn giữa Data Warehouse, Data Lake hay Data Lakehouse để tối ưu chi phí và hiệu quả phân tích dài hạn.

---

### Hướng dẫn tự chấm điểm (dùng AI)

Copy toàn bộ code và kết quả của bạn, paste vào AI với prompt sau:

```
Tôi vừa hoàn thành bài tập buổi 13 môn Big Data với chủ đề Phân tích dữ liệu trên Cloud với Databricks & Spark SQL.
Hình thức kiểm tra trên lớp sẽ là: Kiểm tra tài khoản Databricks đã tạo + Demo trực tiếp việc upload dữ liệu lên DBFS và viết ít nhất 3 câu lệnh Spark SQL truy vấn kết quả doanh thu/khách hàng từ dataset thực tế.

[Dán code và output của bạn vào đây]

Hãy đánh giá bài làm của tôi theo các tiêu chí sau:
1. Độ chính xác của các câu lệnh Spark SQL so với starter template và yêu cầu đề bài.
2. Khả năng giải thích các khái niệm lý thuyết về Data Lakehouse và Databricks.
3. Sự logic trong các lập luận phân tích tình huống kinh doanh ở Phần 3.

Cuối cùng, đặt cho tôi 2 câu hỏi vấn đáp mà bạn cho rằng giảng viên sẽ hỏi nếu nhìn vào bài làm này.
```

# Hướng Dẫn Thực Hành Big Data - E-commerce Dataset

Tài liệu này lưu trữ toàn bộ quá trình đã thực hiện, thông tin kết nối database, các câu hỏi bài tập SQL phân tích và code mẫu PySpark/Pandas để bạn tiếp tục thực hành sau này.

---

## 1. Thông Tin Môi Trường & Kết Nối

- **Dataset gốc**: [ECommerce_Shipping_Data.csv](file:///D:/Ai/BD2/25.6/ECommerce_Shipping_Data.csv)
- **Hệ quản trị CSDL**: MySQL (chạy trong Docker Container `mysql_container`)
- **Thông số kết nối**:
  - **Host**: `localhost`
  - **Port**: `3306`
  - **User**: `root`
  - **Password**: `root`
  - **Database**: `ecommerce_db`
  - **Table**: `shipping_data`

---

## 2. Kịch Bản Python Đang Có Trong Thư Mục

1. **[import_ecommerce.py](file:///D:/Ai/BD2/25.6/import_ecommerce.py)**: Đọc CSV và import vào MySQL (đã chạy thành công, import 10,999 dòng).
2. **[query_ecommerce.py](file:///D:/Ai/BD2/25.6/query_ecommerce.py)**: Kết nối MySQL từ Python bằng Pandas và chạy thử các truy vấn mẫu.
   - *Cách chạy*: `python query_ecommerce.py`

---

## 3. Các Bài Tập SQL Phân Tích (Thực hành trên MySQL CLI)

Bạn truy cập vào terminal MySQL bằng lệnh:
```bash
docker exec -it mysql_container mysql -u root -p
# Nhập mật khẩu: root
# Gõ tiếp: USE ecommerce_db;
```

### Bài 1: Thống kê số lượng đơn hàng và tỉ lệ trễ hạn theo Block nhà kho (Warehouse Block)
```sql
SELECT 
    Warehouse_Block,
    COUNT(*) AS total_orders,
    AVG(Customer_Rating) AS avg_customer_rating,
    SUM(CASE WHEN Reached_on_Time = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*) AS late_rate_pct
FROM shipping_data
GROUP BY Warehouse_Block
ORDER BY Warehouse_Block;
```

### Bài 2: Mối quan hệ giữa phương thức vận chuyển và tỉ lệ trễ đơn
```sql
SELECT 
    Mode_of_Shipment,
    COUNT(*) AS total_orders,
    AVG(Cost_of_the_Product) AS avg_cost,
    SUM(CASE WHEN Reached_on_Time = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*) AS late_rate_pct
FROM shipping_data
GROUP BY Mode_of_Shipment
ORDER BY late_rate_pct DESC;
```

### Bài 3: Phân hạng (Ranking) đơn hàng giá trị cao nhất theo từng Khối Kho (Window Function)
```sql
SELECT 
    Order_ID,
    Warehouse_Block,
    Cost_of_the_Product,
    DENSE_RANK() OVER (PARTITION BY Warehouse_Block ORDER BY Cost_of_the_Product DESC) AS cost_rank
FROM shipping_data
LIMIT 30;
```

---

## 4. Code Mẫu Tích Hợp PySpark (Big Data Stack)

Khi học đến phần Spark kết nối cơ sở dữ liệu qua JDBC, bạn có thể tham khảo mẫu code PySpark dưới đây:

```python
from pyspark.sql import SparkSession

# 1. Khởi tạo Spark Session với cấu hình driver JDBC MySQL
spark = SparkSession.builder \
    .appName("MySQL-BigData-Connection") \
    .config("spark.jars", "path/to/mysql-connector-j-9.x.x.jar") \
    .getOrCreate()

# 2. Cấu hình JDBC properties
mysql_properties = {
    "user": "root",
    "password": "root",
    "driver": "com.mysql.cj.jdbc.Driver"
}
jdbc_url = "jdbc:mysql://localhost:3306/ecommerce_db"

# 3. Đọc dữ liệu từ bảng MySQL vào Spark DataFrame
df = spark.read.jdbc(url=jdbc_url, table="shipping_data", properties=mysql_properties)

# 4. Hiển thị thông tin
df.printSchema()
df.show(5)

# 5. Lưu trữ dưới dạng Parquet (Tối ưu Columnar Storage)
df.write.mode("overwrite").parquet("D:/Ai/BD2/25.6/ecommerce_shipping.parquet")
```

---

*Chúc bạn học tập tốt và thực hành hiệu quả!*

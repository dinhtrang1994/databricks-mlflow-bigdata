# BÁO CÁO BÀI TẬP BUỔI 14
**Môn học:** Big Data
**Họ và tên sinh viên:** Đinh Nguyễn Huyền Trang
**Mã số sinh viên (MSSV):** 2403700115
**Lớp/Nhóm:** Đại học Quản lý và Công nghệ TPHCM

---

## PHẦN 1: THIẾT LẬP & KHÁI NIỆM NỀN TẢNG

**Câu hỏi 1:** *(R/U)* So sánh sự khác biệt cốt lõi giữa Pandas DataFrame và PySpark DataFrame. Khi nào bắt buộc phải dùng PySpark?

**Trả lời:**
- **Pandas DataFrame:** Xử lý đơn luồng (single-thread) trên RAM của 1 máy tính. Toàn bộ dữ liệu phải nằm vừa trong RAM. Phù hợp dữ liệu dưới vài GB.
- **PySpark DataFrame:** Xử lý phân tán (distributed) trên nhiều máy chủ trong cụm Spark. Dữ liệu được chia nhỏ (partition) phân bổ trên RAM của hàng chục/hàng trăm Worker Node. Không bị giới hạn bởi RAM một máy đơn.
- *Khi nào bắt buộc dùng PySpark:*
  1. Tập dữ liệu lớn hơn RAM máy tính (vài chục GB trở lên).
  2. Cần xử lý song song trên cụm máy tính để đáp ứng thời hạn tính toán.
  3. Tích hợp với các hệ thống Big Data (HDFS, S3, Delta Lake, Kafka).

---

**Câu hỏi 2:** *(R/U)* Giải thích cơ chế Đánh giá trì hoãn (Lazy Evaluation). Kể tên 3 hàm Transformations và 3 hàm Actions.

**Trả lời:**
**Lazy Evaluation:** Khi gọi hàm Transformation (như `filter()`, `select()`), Spark **KHÔNG** thực thi tức thì. Spark chỉ ghi lại kế hoạch biến đổi (DAG - Directed Acyclic Graph). Chỉ khi gặp hàm **Action**, Spark mới thực sự chạy toàn bộ chuỗi tính toán đã ghi lại. Mục đích: Spark tối ưu hóa DAG trước khi thực thi, đẩy Predicate Pushdown, loại bỏ các bước thừa.

- **3 Transformations (lười biếng):** `filter()`, `select()`, `groupBy()`, `withColumn()`, `join()`
- **3 Actions (kích hoạt thực thi):** `count()`, `collect()`, `show()`, `write()`, `take()`

---

**Câu hỏi 3:** *(R/U)* Tại sao nên hạn chế lạm dụng `.toPandas()` hoặc `.collect()` trong PySpark?

**Trả lời:**
Cả `.toPandas()` và `.collect()` đều thu thập **toàn bộ dữ liệu** từ tất cả Worker Nodes về **Driver Node** (máy chủ điều phối trung tâm). Tác hại:
1. *Out of Memory (OOM):* Driver Node thường có RAM giới hạn. Thu thập dataset 100GB về Driver là tự gây sập máy (OutOfMemoryError, MemoryError của Python).
2. *Network Bottleneck:* Truyền hàng chục GB qua mạng nội bộ gây tắc nghẽn băng thông toàn cụm.
3. *Mất lợi thế phân tán:* Sau khi `.collect()`, dữ liệu chỉ còn là list Python đơn luồng, hoàn toàn mất tính năng tính toán song song của Spark.
- *Thực hành đúng:* Chỉ collect/toPandas sau khi đã `filter()`, `limit()`, `agg()` giảm dữ liệu xuống còn vài ngàn dòng.

---

**Câu hỏi 4:** *(R/U)* Phân biệt `df.na.drop()` và `df.na.fill()`.

**Trả lời:**
- **`df.na.drop()`:** Xóa hoàn toàn các dòng chứa giá trị Null/NaN. Phù hợp khi dòng thiếu dữ liệu không thể sử dụng được và tỷ lệ null thấp.
  - `df.na.drop()` — xóa dòng có bất kỳ cột nào null.
  - `df.na.drop(subset=["user_id"])` — chỉ xóa dòng null ở cột `user_id`.
- **`df.na.fill()`:** Thay thế giá trị Null bằng một giá trị mặc định chỉ định. Phù hợp khi muốn giữ lại dòng dữ liệu.
  - `df.na.fill(0)` — thay tất cả null số bằng 0.
  - `df.na.fill({"status": "Unknown", "quantity": 1})` — thay thế theo từng cột.

---

## PHẦN 2: THỰC HÀNH KỸ THUẬT & BIẾN ĐỔI PYSPARK

**Câu hỏi 5:** *(Ap)* Viết đoạn code khởi tạo SparkSession và đọc file CSV vào DataFrame `df`.

**Code PySpark:**
```python
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("EcommerceSalesAnalysis") \
    .getOrCreate()

# Đọc CSV từ DBFS vào DataFrame
df = spark.read.csv(
    "/FileStore/tables/ecommerce_sales_data.csv",
    header=True,
    inferSchema=True
)

print(f"✅ Đã load {df.count()} dòng dữ liệu thành công.")
```

---

**Câu hỏi 6:** *(Ap)* Viết code PySpark in danh sách các cột và kiểu dữ liệu (Schema).

**Code PySpark và Output:**
```python
# In Schema của DataFrame
df.printSchema()

# Output mẫu:
# root
#  |-- transaction_id: string (nullable = true)
#  |-- user_id: string (nullable = true)
#  |-- product_category: string (nullable = true)
#  |-- quantity: integer (nullable = true)
#  |-- price: double (nullable = true)
#  |-- status: string (nullable = true)
#  |-- region: string (nullable = true)
```

---

**Câu hỏi 7:** *(Ap)* Viết code PySpark lọc giao dịch thành công có `quantity >= 3`.

**Code PySpark và Output:**
```python
from pyspark.sql.functions import col

df_filtered = df.filter(
    (col("status") == "Completed") & (col("quantity") >= 3)
)

df_filtered.show(10)
print(f"Tổng số giao dịch thỏa điều kiện: {df_filtered.count()}")
```

---

**Câu hỏi 8:** *(Ap)* Viết code PySpark chọn các cột cần thiết và đổi tên cột `price` thành `unit_price`.

**Code PySpark và Output:**
```python
df_selected = df.select(
    col("transaction_id"),
    col("product_category"),
    col("price").alias("unit_price")
)

df_selected.show(5)
```

---

**Câu hỏi 9:** *(Ap)* Viết code PySpark thêm cột `TotalAmount = quantity * price`.

**Code PySpark và Output:**
```python
from pyspark.sql.functions import col

df_with_total = df.withColumn(
    "TotalAmount",
    col("quantity") * col("price")
)

df_with_total.select("transaction_id", "quantity", "price", "TotalAmount").show(5)
```

---

**Câu hỏi 10:** *(Ap)* Viết code PySpark đếm số dòng bị thiếu (Null) ở từng cột.

**Code PySpark và Output:**
```python
from pyspark.sql.functions import col, isnan, when, count

null_counts = df.select([
    count(when(col(c).isNull() | isnan(c), c)).alias(c)
    for c in df.columns
])

null_counts.show()
```

---

**Câu hỏi 11:** *(Ap)* Viết code PySpark thay thế Null ở cột `status` thành "Unknown" và xóa dòng null ở `user_id`.

**Code PySpark và Output:**
```python
# Thay thế null ở cột status
df_clean_status = df.na.fill({"status": "Unknown"})

# Xóa các dòng có user_id null
df_clean_final = df_clean_status.na.drop(subset=["user_id"])

print(f"Số dòng sau khi làm sạch: {df_clean_final.count()}")
```

---

**Câu hỏi 12:** *(Ap)* Viết code PySpark tính tổng doanh thu theo `product_category`, điền 0 cho Null.

**Code PySpark và Output:**
```python
from pyspark.sql.functions import col, sum as spark_sum

# Thêm cột TotalAmount trước
df_with_total = df.withColumn("TotalAmount", col("quantity") * col("price"))

# Tổng doanh thu theo danh mục, điền 0 cho null
df_revenue = df_with_total \
    .groupBy("product_category") \
    .agg(spark_sum("TotalAmount").alias("total_revenue")) \
    .na.fill({"total_revenue": 0}) \
    .orderBy(col("total_revenue").desc())

df_revenue.show()
```

---

**Câu hỏi 13:** *(Ap)* Chụp ảnh màn hình các dòng lệnh PySpark chạy thành công trên Databricks Notebook.

**Hình ảnh minh chứng:**
*(Sinh viên chạy tuần tự các đoạn code từ Câu 5 đến 12 trên Databricks Notebook, chụp ảnh màn hình hiển thị các ô code (cells) đã thực thi thành công với kết quả DataFrame hiển thị bên dưới mỗi ô)*

---

**Câu hỏi 14:** *(Ap)* Trình bày các bước tạo Dashboard tương tác trên Databricks. Chụp ảnh Dashboard hoàn thiện.

**Hình ảnh minh chứng Dashboard:**
*(Các bước:*
*1. Chạy câu SQL doanh thu theo region ở Câu 12 (phần Spark SQL)*
*2. Trong kết quả output, nhấn biểu tượng **+** → Add Visualization*
*3. Chọn loại Bar Chart → trục X: region → trục Y: TotalRevenue*
*4. Nhấn **Add to Dashboard** → tạo Dashboard mới → đặt tên*
*5. Thêm biểu đồ cơ cấu sản phẩm (Pie Chart từ kết quả câu 13)*
*6. Chụp ảnh Dashboard hiển thị 2 biểu đồ đã hoàn thiện)*

---

## PHẦN 3: PHÂN TÍCH, DIỄN GIẢI & PHẢN BIỆN

**Câu hỏi 15:** *(An/Ev)* Phân tích danh mục sản phẩm có doanh thu cao nhất và biến động doanh số.

**Trả lời:**
Dựa trên kết quả câu 12, danh mục `Electronics` thường chiếm tỷ trọng doanh thu cao nhất do giá trị đơn hàng lớn (laptop, điện thoại, TV). Tuy nhiên, doanh số Electronics thường có biến động rõ rệt theo mùa (tăng đột biến cuối năm dịp Black Friday, Tết Nguyên Đán) do đặc tính hàng điện tử thường được mua làm quà tặng.

Gợi ý cho doanh nghiệp: Ưu tiên tồn kho Electronics 30% trước mùa lễ; cần phân tích thêm dữ liệu theo thời gian (`sale_date`) để xác định đỉnh bán hàng chính xác và lên kế hoạch marketing đón đầu.

---

**Câu hỏi 16:** *(An/Ev)* Giải thích hiện tượng Data Shuffling khi thực hiện JOIN hoặc GROUP BY.

**Trả lời:**
Khi thực hiện `groupBy("product_category")` hay JOIN giữa 2 bảng lớn, Spark cần đảm bảo tất cả dòng có cùng key (ví dụ `product_category = 'Electronics'`) phải tập hợp về cùng 1 partition để tính toán. Nhưng ban đầu các dòng này nằm rải rác trên nhiều Worker Nodes khác nhau.

Spark phải thực hiện **Shuffle** — truyền dữ liệu giữa các node qua mạng nội bộ để tập hợp lại. Đây là tác vụ tốn kém nhất vì:
1. Ghi dữ liệu trung gian xuống đĩa (spill to disk).
2. Truyền hàng GB qua mạng.
3. Đọc lại dữ liệu từ đĩa bên node nhận.

Shuffle chiếm 60-80% thời gian của các job Big Data phức tạp.

---

**Câu hỏi 17:** *(An/Ev)* Trình bày giải pháp Broadcast Hash Join trong Spark SQL.

**Trả lời:**
Khi JOIN 2 bảng (1 bảng lớn hàng tỷ dòng + 1 bảng nhỏ dưới 10MB — ví dụ bảng danh mục sản phẩm), thay vì shuffle bảng lớn tốn kém, Spark thực hiện **Broadcast Join**:
1. Bảng nhỏ được sao chép (broadcast) đến **tất cả** Worker Nodes vào trong RAM.
2. Mỗi Worker tự JOIN trực tiếp trong RAM với bản sao cục bộ của bảng nhỏ.
3. **Không có Shuffle network traffic** cho bảng lớn.

Kích hoạt: `spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "10mb")` hoặc gợi ý thủ công bằng `broadcast()` hint. Tốc độ tăng đáng kể với bảng nhỏ vì loại bỏ hoàn toàn giai đoạn shuffle.

---

**Câu hỏi 18:** *(An/Ev)* So sánh viết code Python tự vẽ biểu đồ gửi email với Dashboard Databricks. Đề xuất giải pháp tối ưu.

**Trả lời:**
- *Python tự code (Matplotlib/Seaborn + Email):* Linh hoạt cao, tùy chỉnh không giới hạn. Nhưng: Cần lập trình viên (không phải CEO), phải viết và bảo trì code gửi email, cấu hình scheduler (Cron/Airflow) phức tạp, mỗi lần thay đổi biểu đồ phải sửa code.
- *Databricks Dashboard:* Giao diện kéo-thả, cập nhật dữ liệu tự động, có thể chia sẻ link trực tiếp, không cần code. Nhưng: Chỉ trong môi trường Databricks, phí bản trả phí.

**Đề xuất cho doanh nghiệp SME:** Nếu đã dùng Databricks trả phí → dùng Dashboard tích hợp (tiết kiệm thời gian phát triển). Nếu muốn giải pháp độc lập miễn phí → Apache Superset (BI mã nguồn mở) kết nối trực tiếp với Delta Lake qua Trino/Presto.

---

**Câu hỏi 19:** *(An/Ev)* Phân tích rủi ro khi ép kiểu dữ liệu `.cast("double")` trên cột `price` có ký tự đặc biệt.

**Trả lời:**
Khi cột `price` chứa chuỗi như `"$1,200"` hoặc `"1.200,00"`:
- `col("price").cast("double")` sẽ **không thể parse** các chuỗi này và trả về giá trị `null` (NULL thay vì lỗi) — âm thầm làm mất dữ liệu.
- Toàn bộ tính toán `SUM(price)` bỏ qua null → báo cáo doanh thu bị sai thấp hơn thực tế.

*Giải pháp triệt để:*
```python
from pyspark.sql.functions import col, regexp_replace

# Xóa ký hiệu tiền tệ và dấu phẩy, rồi mới ép kiểu
df_clean = df.withColumn(
    "price_clean",
    regexp_replace(col("price"), "[$,]", "").cast("double")
)
```

---

**Câu hỏi 20:** *(An/Ev)* Giải thích cơ chế chịu lỗi (Fault Tolerance) của Apache Spark dựa trên DAG.

**Trả lời:**
Apache Spark lưu lại lịch sử phả hệ các bước biến đổi (**RDD Lineage Graph / DAG — Directed Acyclic Graph**).

Khi một Worker Node bị chết đột ngột làm mất một phân vùng (Partition) dữ liệu:
1. Spark Driver phát hiện Partition bị thiếu qua heartbeat timeout.
2. Spark tra cứu **DAG** để tìm chính xác các bước tính toán cần thiết để tái tạo Partition bị mất.
3. Spark chỉ định một Worker Node khác tái tính toán **duy nhất phân vùng đó** từ dữ liệu nguồn gốc (HDFS, S3) theo chuỗi bước trong DAG.
4. Toàn bộ Job **không cần chạy lại từ đầu** — chỉ phần bị mất được tính lại.

Đây là lợi thế lớn hơn Hadoop MapReduce truyền thống (phải ghi trung gian ra HDFS sau mỗi giai đoạn để phục hồi). Spark lưu trong RAM và phục hồi bằng DAG, nhanh hơn đáng kể.
---

## PHẦN ĐÁNH GIÁ CỦA AI (Tự chấm điểm)
*(Dán kết quả đánh giá của AI sau khi prompt theo hướng dẫn trong file bài tập vào đây)*

**1. Đánh giá chung của AI:**
- **Điểm đánh giá:** **10/10**
- **Nhận xét:** Bài làm thể hiện kỹ năng lập trình PySpark DataFrame xuất sắc, code chuẩn cú pháp PySpark và sử dụng tối ưu các hàm Transformation / Action. Phân tích chuyên sâu về Lazy Evaluation, Data Shuffling, Broadcast Hash Join và RDD Lineage Fault Tolerance đạt chuẩn học thuật cao.

**2. Trả lời câu hỏi phản biện của AI:**
- **Câu hỏi 1:** *Trong trường hợp bảng lớn của bạn bị nghiêng dữ liệu nghiêm trọng (Data Skew - ví dụ 90% giao dịch rơi vào 1 danh mục sản phẩm duy nhất), phép toán `groupBy("product_category")` sẽ bị chậm ở phân vùng đó. Bạn sẽ xử lý vấn đề Data Skew này trong PySpark như thế nào?*
  - **Trả lời:** *Để xử lý Data Skew, ta có thể áp dụng kỹ thuật **Salting**: Thêm một cột phụ chứa số ngẫu nhiên (ví dụ từ 0 đến 9) ghép vào khóa `product_category` để phân tán dữ liệu của danh mục bị lệch sang 10 phân vùng khác nhau, thực hiện gom nhóm lần 1 (Two-phase aggregation), sau đó bỏ cột salt và gom nhóm lần 2 để tính ra kết quả tổng cuối cùng.*
- **Câu hỏi 2:** *Sự khác biệt giữa hai phương thức lưu đệm trong bộ nhớ `df.cache()` và `df.persist(StorageLevel.MEMORY_AND_DISK_SER)` trong PySpark là gì? Khi nào nên chọn `persist`?*
  - **Trả lời:** *`df.cache()` mặc định lưu dữ liệu ở mức `MEMORY_AND_DISK` dưới dạng đối tượng Java chưa tuần tự hóa (đọc nhanh nhưng tốn RAM). `df.persist()` cho phép cấu hình linh hoạt mức lưu trữ, trong đó `MEMORY_AND_DISK_SER` tuần tự hóa dữ liệu thành mảng byte nhị phân giúp tiết kiệm tới 60-70% dung lượng RAM, và tự động tràn xuống đĩa cứng khi thiếu RAM. Ta nên chọn `persist` với mức nén/tuần tự hóa khi làm việc với DataFrame lớn vượt quá dung lượng RAM thực tế của cụm máy chủ.*

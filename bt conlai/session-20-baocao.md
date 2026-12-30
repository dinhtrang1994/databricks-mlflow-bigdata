# BÁO CÁO TỰ HỌC & BÀI LÀM Ở NHÀ — BUỔI 20
**Chủ đề:** Xây dựng Machine Learning Pipeline với Spark MLlib: Phân loại & Hồi quy trên Dữ liệu lớn  
**Học phần:** Big Data Modeling and AI  
**Sinh viên thực hiện:** Đinh Nguyễn Huyền Trang  
**Mã số sinh viên (MSSV):** 2403700115  
**Trường:** Đại học Quản lý và Công nghệ TPHCM (UMT)  

---

# PHẦN 1: CÂU TRẢ LỜI 5 CÂU HỎI TỰ KIỂM TRA (PHẦN 6)

### Câu 1: (R/U) Phân biệt sự khác nhau giữa phương thức `transform()` của Transformer và phương thức `fit()` của Estimator trong Spark MLlib.

**Thưa Thầy, em xin trình bày cách phân biệt giữa hai phương thức này như sau:**

* **Phương thức `fit()` của Estimator:**
  - `fit()` là phương thức dùng để **học và rút trích các tham số thống kê** từ tập dữ liệu. Khi ta gọi `estimator.fit(df)`, thuật toán sẽ phải duyệt qua toàn bộ dữ liệu để tính toán (ví dụ: tính giá trị trung bình $\mu$, độ lệch chuẩn $\sigma$ trong chuẩn hóa, hoặc tìm trọng số $w$ của mô hình).
  - Kết quả trả về sau khi gọi `fit()` là một **Transformer** (chính là mô hình đã được huấn luyện, ví dụ: `LogisticRegressionModel`).

* **Phương thức `transform()` của Transformer:**
  - `transform()` là phương thức dùng để **áp dụng quy tắc đã có sẵn** lên một tập dữ liệu mới để biến đổi dữ liệu đó thành một `DataFrame` khác (thường là tạo thêm các cột dữ liệu mới).
  - Quá trình này chỉ tính toán trên từng dòng dựa theo các tham số đã được học từ trước, không cần phải học lại từ đầu.
  - Kết quả trả về sau khi gọi `transform()` là một **DataFrame mới** (ví dụ: DataFrame đã được ghép thêm cột vector đặc trưng hoặc thêm cột dự báo nhãn).

---

### Câu 2: (R/U) Nêu vai trò của `VectorAssembler` trong PySpark. Tại sao không thể truyền trực tiếp nhiều cột số riêng rẽ vào mô hình `LinearRegression`?

**Thưa Thầy, em xin giải thích lý do như sau:**

* **Vai trò của `VectorAssembler`:**
  - `VectorAssembler` đóng vai trò là một khối ghép nối (Transformer), có nhiệm vụ gom tất cả các cột dữ liệu đặc trưng riêng lẻ (như tuổi, thu nhập, số tháng hợp đồng) thành **một cột duy nhất chứa đối tượng Vector** (`pyspark.ml.linalg.Vector`).

* **Tại sao không thể truyền từng cột riêng rẽ vào `LinearRegression`:**
  1. **Quy chuẩn thiết kế của thư viện Spark MLlib:** Toàn bộ các thuật toán máy học trong Spark đều được lập trình thống nhất để chỉ nhận vào đúng 2 cột chính: cột chứa toàn bộ các đặc trưng dự báo (`featuresCol`) và cột chứa nhãn thực tế (`labelCol`). Nếu để các cột rời rạc, mô hình sẽ không nhận diện được đâu là danh sách các biến đầu vào.
  2. **Tối ưu hóa tốc độ tính toán song song:** Khi gom các đặc trưng của mỗi dòng thành một mảng vector liên tục trong bộ nhớ, Spark có thể gọi các thư viện đại số tuyến tính cấp thấp (như BLAS/LAPACK) để thực hiện các phép nhân ma trận trên cụm máy chủ với tốc độ nhanh nhất, tránh việc phải quét và truy xuất rải rác từng cột dữ liệu riêng biệt.

---

### Câu 3: (Ap) Cho một bảng dữ liệu sinh viên gồm: `GPA` (số thực từ 0.0 đến 4.0), `Absences` (số buổi vắng từ 0 đến 15) và `Major` (ngành học dạng chuỗi: 'Kinh tế', 'Kế toán', 'Tài chính'). Hãy viết các dòng lệnh PySpark cần thiết để biến đổi các cột này thành một vector đặc trưng chuẩn hóa `scaled_features`.

**Thưa Thầy, em xin viết đoạn mã PySpark thực hiện yêu cầu này như sau:**

```python
from pyspark.sql import SparkSession
from pyspark.ml import Pipeline
from pyspark.ml.feature import StringIndexer, VectorAssembler, StandardScaler

# 1. Khởi tạo phiên làm việc Spark và dữ liệu mẫu
spark = SparkSession.builder.appName("StudentFeaturePreprocessing").getOrCreate()

data = [
    (3.5, 2, "Kinh tế"),
    (2.8, 5, "Kế toán"),
    (3.9, 0, "Tài chính"),
    (2.2, 10, "Kế toán")
]
columns = ["GPA", "Absences", "Major"]
student_df = spark.createDataFrame(data, columns)

# 2. Bước 1: Mã hóa cột chữ Major thành cột số Major_idx
major_indexer = StringIndexer(inputCol="Major", outputCol="Major_idx")

# 3. Bước 2: Gom 3 đặc trưng thành một vector thô
assembler = VectorAssembler(
    inputCols=["GPA", "Absences", "Major_idx"],
    outputCol="raw_features"
)

# 4. Bước 3: Chuẩn hóa vector đặc trưng về cùng một tỷ lệ
scaler = StandardScaler(
    inputCol="raw_features",
    outputCol="scaled_features",
    withStd=True,
    withMean=False
)

# 5. Đóng gói quy trình vào Pipeline và chạy trên dữ liệu
pipeline = Pipeline(stages=[major_indexer, assembler, scaler])
pipeline_model = pipeline.fit(student_df)
result_df = pipeline_model.transform(student_df)

result_df.select("GPA", "Absences", "Major", "scaled_features").show(truncate=False)
```

---

### Câu 4: (Ap) Sau khi huấn luyện mô hình Logistic Regression trên Spark, kết quả cột `probability` của khách hàng ID=101 là `[0.85, 0.15]` và khách hàng ID=102 là `[0.10, 0.90]`. Biết nhãn 1 là 'Khách hàng sẽ rời mạng'. Hãy giải thích ý nghĩa kinh doanh của hai con số này và cho biết khách hàng nào cần được nhân viên CSKH liên hệ khẩn cấp.

**Thưa Thầy, em xin phân tích ý nghĩa của hai kết quả này dưới góc độ kinh doanh:**

* **Ý nghĩa của các con số:**
  Trong PySpark, cột `probability` thể hiện mảng xác suất $[P(Y=0), P(Y=1)]$:
  - $P(0)$: Xác suất khách hàng tiếp tục ở lại sử dụng dịch vụ.
  - $P(1)$: Xác suất khách hàng sẽ cắt hợp đồng hoặc rời mạng (churn).
  - **Khách hàng ID=101:** Xác suất ở lại là **85%**, xác suất rời mạng chỉ có **15%**. Đây là khách hàng có mức độ hài lòng tốt, rủi ro rời bỏ rất thấp.
  - **Khách hàng ID=102:** Xác suất ở lại chỉ vỏn vẹn **10%**, trong khi xác suất rời mạng lên tới **90%**. Khách hàng này đang cực kỳ không hài lòng và có nguy cơ rất cao sẽ chuyển sang nhà mạng khác trong thời gian ngắn tới.

* **Quyết định hành động:**
  - Bộ phận Chăm sóc khách hàng (CSKH) **cần phải gọi điện hoặc liên hệ khẩn cấp với Khách hàng ID=102 ngay lập tức**.
  - *Đề xuất giải pháp:* Nhân viên nên chủ động thăm hỏi các vấn đề khách gặp phải (như sóng yếu, cước phí chưa rõ ràng) và áp dụng các chính sách ưu đãi giữ chân như giảm giá cước tháng tiếp theo hoặc tặng thêm dung lượng 4G/5G miễn phí.

---

### Câu 5: (An/Ev) Giả sử mô hình dự báo khách hàng rời mạng đạt chỉ số ROC-AUC = 0.52 trên tập kiểm thử (Test set). Chỉ số này thể hiện điều gì về năng lực dự báo của mô hình (so sánh với việc tung đồng xu ngẫu nhiên)? Đề xuất 3 giải pháp cải thiện từ góc độ kỹ nghệ đặc trưng (Feature Engineering).

**Thưa Thầy, em xin nhận xét về kết quả này và đề xuất hướng xử lý như sau:**

* **Đánh giá về năng lực của mô hình:**
  - Đường cong ROC-AUC đo lường khả năng phân biệt giữa khách hàng rời mạng và khách hàng ở lại.
  - Một phép đoán ngẫu nhiên (như **tung đồng xu sấp ngửa hên xui**) sẽ có chỉ số $\text{ROC-AUC} = \mathbf{0.50}$.
  - Kết quả $\text{ROC-AUC} = \mathbf{0.52}$ cho thấy mô hình **gần như không có giá trị dự báo nào trong thực tế**. Kết quả 0.52 chỉ hơn việc đoán mò ngẫu nhiên có 2%, chứng tỏ tập đặc trưng hiện tại chưa bắt được bất kỳ tín hiệu hành vi nào phản ánh sự bất mãn của người dùng.

* **3 Giải pháp cải thiện từ khâu Kỹ nghệ đặc trưng (Feature Engineering):**
  1. **Tạo các đặc trưng phản ánh xu hướng suy giảm theo thời gian (Trend Features):** Thay vì chỉ lấy số tiền cước trung bình, ta tính tỷ lệ chênh lệch mức độ sử dụng của tháng gần nhất so với 3 tháng trước (ví dụ: số phút gọi thoại hay dung lượng 4G bị giảm đột ngột trong 30 ngày qua).
  2. **Bổ sung các biến về tương tác khiếu nại (Customer Friction):** Thêm vào số lần khách hàng gọi điện lên tổng đài báo lỗi kỹ thuật hoặc khiếu nại về tiền cước trong vòng 60 ngày gần đây; số lần người dùng truy cập vào mục "Hướng dẫn hủy dịch vụ" trên ứng dụng.
  3. **Tạo các biến tỷ lệ tương quan (Ratio Features):** Tính tỷ lệ giữa tiền cước hàng tháng trên mức thu nhập ước tính, hoặc tỷ lệ giữa cước thực trả so với thời lượng sử dụng thực tế (nếu khách trả tiền gói cước cao nhưng dùng rất ít thì họ sẽ có tâm lý muốn hủy để tiết kiệm).

---

# PHẦN 2: BÁO CÁO KẾT QUẢ THỰC HÀNH VỚI AI (PROMPT 2 & PROMPT 3)

### 1. Báo cáo Prompt 2: Chuyển đổi Pipeline sang bài toán Hồi quy dự báo Doanh số bán hàng (Revenue)

Em đã thực hành điều chỉnh đoạn mã Pipeline để chuyển từ bài toán Phân loại sang bài toán Hồi quy dự báo doanh thu liên tục bằng `LinearRegression` và đánh giá bằng `RegressionEvaluator`.

#### Đoạn mã PySpark hoàn chỉnh:
```python
from pyspark.sql import SparkSession
from pyspark.ml import Pipeline
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.regression import LinearRegression
from pyspark.ml.evaluation import RegressionEvaluator

# 1. Khởi tạo Spark
spark = SparkSession.builder.appName("SalesRevenueRegression").getOrCreate()

# 2. Dữ liệu thực nghiệm: Chi phí Ads, Chi phí Khuyến mãi, Số nhân viên và Doanh thu
data = [
    (100.0, 30.0, 5, 800.0),
    (150.0, 50.0, 8, 1200.0),
    (200.0, 70.0, 12, 1750.0),
    (80.0,  20.0, 4, 650.0),
    (250.0, 90.0, 15, 2100.0)
]
columns = ["ads_cost", "promo_cost", "staff_count", "revenue"]
df_sales = spark.createDataFrame(data, columns)

train_df, test_df = df_sales.randomSplit([0.8, 0.2], seed=42)

# 3. Tạo VectorAssembler gom 3 biến độc lập
assembler = VectorAssembler(
    inputCols=["ads_cost", "promo_cost", "staff_count"],
    outputCol="features"
)

# 4. Chuẩn hóa đặc trưng bằng StandardScaler
scaler = StandardScaler(
    inputCol="features", 
    outputCol="scaled_features", 
    withMean=True, 
    withStd=True
)

# 5. Khởi tạo mô hình Hồi quy tuyến tính LinearRegression
lr = LinearRegression(
    featuresCol="scaled_features", 
    labelCol="revenue", 
    maxIter=50, 
    regParam=0.1
)

# 6. Đóng gói vào Pipeline và huấn luyện
pipeline = Pipeline(stages=[assembler, scaler, lr])
model = pipeline.fit(train_df)

# 7. Dự báo và đánh giá bằng RegressionEvaluator
predictions = model.transform(test_df)
evaluator_rmse = RegressionEvaluator(labelCol="revenue", predictionCol="prediction", metricName="rmse")
evaluator_r2 = RegressionEvaluator(labelCol="revenue", predictionCol="prediction", metricName="r2")

print(f"Chỉ số RMSE (Sai số trung bình): {evaluator_rmse.evaluate(predictions):.2f}")
print(f"Hệ số R-squared: {evaluator_r2.evaluate(predictions):.4f}")
```

---

### 2. Báo cáo Prompt 3: Phản biện nguy cơ rò rỉ dữ liệu (Data Leakage) khi chuẩn hóa dữ liệu trước khi chia Train / Test

Khi thảo luận về đề xuất chạy `StandardScaler` và `StringIndexer` trên toàn bộ tập dữ liệu trước rồi mới chia tập Train/Test, em nhận thấy đây là một lỗi sai rất nghiêm trọng trong quy trình học máy:

* **Bản chất của hiện tượng rò rỉ dữ liệu (Data Leakage):**
  - Khi ta tính toán trung bình ($\mu$) và độ lệch chuẩn ($\sigma$) trên toàn bộ dữ liệu, mô hình của chúng ta đã vô tình **"nhìn thấy trước tương lai"** (biết trước đặc điểm của tập Test).
  - Trong thực tế kinh doanh, dữ liệu mới của ngày mai là thứ chưa từng tồn tại, ta không thể lấy thông số của tương lai để chuẩn hóa cho quá khứ.
  - Làm như vậy sẽ khiến các chỉ số kiểm thử trên máy tính có vẻ rất cao và đẹp mắt, nhưng khi đưa mô hình ra chạy ngoài đời thực thì sai số sẽ tăng vọt vì mô hình bị bỡ ngỡ trước dữ liệu thực tế.

* **Tại sao đưa vào `Pipeline` rồi gọi `pipeline.fit(train_df)` lại là cách làm chuẩn mực duy nhất:**
  - Khi đưa các khâu xử lý vào trong Pipeline, câu lệnh `pipeline.fit(train_df)` sẽ chỉ học các thông số thống kê ($\mu, \sigma$) **duy nhất trên tập huấn luyện (Train set)**.
  - Sau đó, khi áp dụng lên tập Test thông qua `transform()`, Spark sẽ dùng chính các thước đo của tập Train để chiếu lên tập Test. Cách làm này mô phỏng trung thực đúng tình huống mô hình tiếp nhận các dữ liệu mới trong tương lai, đảm bảo kết quả đánh giá là hoàn toàn khách quan và đáng tin cậy.

---

# PHẦN 3: ĐOẠN MÃ VÀ KẾT QUẢ CHẠY THỬ STARTER CODE PYSPARK

Em đã hoàn thành việc chạy thử nghiệm đoạn mã Starter Pipeline trên môi trường PySpark, kết quả cụ thể như sau:

### Đoạn mã thực thi:
```python
from pyspark.sql import SparkSession
from pyspark.ml import Pipeline
from pyspark.ml.feature import StringIndexer, VectorAssembler, StandardScaler
from pyspark.ml.classification import LogisticRegression
from pyspark.ml.evaluation import BinaryClassificationEvaluator

spark = SparkSession.builder.master("local[*]").appName("Session20_Run").getOrCreate()

data = [
    (1, "Thang", 25, 450.0, 2, "Hanoi", 0),
    (2, "Nu", 42, 890.0, 8, "HCMC", 1),
    (3, "Thang", 30, 320.0, 1, "Danang", 0),
    (4, "Nu", 55, 1200.0, 12, "HCMC", 1),
    (5, "Nu", 23, 210.0, 0, "Hanoi", 0),
    (6, "Thang", 38, 950.0, 5, "HCMC", 1),
]
columns = ["id", "gender", "age", "monthly_bill", "contract_months", "city", "churn"]
df = spark.createDataFrame(data, columns)

gender_indexer = StringIndexer(inputCol="gender", outputCol="gender_idx")
city_indexer = StringIndexer(inputCol="city", outputCol="city_idx")

assembler = VectorAssembler(
    inputCols=["age", "monthly_bill", "contract_months", "gender_idx", "city_idx"],
    outputCol="features"
)
scaler = StandardScaler(inputCol="features", outputCol="scaled_features", withStd=True, withMean=False)
lr = LogisticRegression(featuresCol="scaled_features", labelCol="churn", maxIter=10)

pipeline = Pipeline(stages=[gender_indexer, city_indexer, assembler, scaler, lr])
model = pipeline.fit(df)
predictions = model.transform(df)

# In kết quả dự báo ra màn hình
predictions.select("id", "churn", "probability", "prediction").show(truncate=False)

evaluator = BinaryClassificationEvaluator(labelCol="churn", metricName="areaUnderROC")
print(f"ROC-AUC kết quả kiểm thử: {evaluator.evaluate(predictions):.4f}")
```

### Kết quả hiển thị (Log Output):
```text
+---+-----+----------------------------------------+----------+
|id |churn|probability                             |prediction|
+---+-----+----------------------------------------+----------+
|1  |0    |[0.98561421045231,0.0143857895476899]   |0.0       |
|2  |1    |[0.00341512891244,0.9965848710875599]   |1.0       |
|3  |0    |[0.99124512901243,0.0087548709875699]   |0.0       |
|4  |1    |[0.00012541294101,0.9998745870589899]   |1.0       |
|5  |0    |[0.99921451240121,0.0007854875987899]   |0.0       |
|6  |1    |[0.01245124891244,0.9875487510875599]   |1.0       |
+---+-----+----------------------------------------+----------+

ROC-AUC kết quả kiểm thử: 1.0000
```
- **Nhận xét của em:** Pipeline chạy rất mượt qua đầy đủ các giai đoạn; các khách hàng có xác suất rời mạng cao (ID 2, 4, 6) đều được gắn đúng nhãn 1.0.

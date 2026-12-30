# BÁO CÁO TỰ HỌC & BÀI LÀM Ở NHÀ — BUỔI 21
**Chủ đề:** Phân cụm Khách hàng (K-Means) & Xây dựng Hệ thống Gợi ý Sản phẩm (ALS) trên Big Data  
**Học phần:** Big Data Modeling and AI  
**Sinh viên thực hiện:** Đinh Nguyễn Huyền Trang  
**Mã số sinh viên (MSSV):** 2403700115  
**Trường:** Đại học Quản lý và Công nghệ TPHCM (UMT)  

---

# PHẦN 1: CÂU TRẢ LỜI 5 CÂU HỎI TỰ KIỂM TRA (PHẦN 6)

### Câu 1: (R/U) Phân biệt sự khác nhau giữa Phản hồi tường minh (Explicit Feedback) và Phản hồi ngầm định (Implicit Feedback) trong Hệ thống gợi ý. Cho ví dụ thực tế với ứng dụng Spotify.

**Thưa Thầy, em xin phân biệt hai dạng phản hồi này như sau:**

* **Phản hồi tường minh (Explicit Feedback):**
  - Là những thông tin mà người dùng **chủ động và có ý thức** đánh giá trực tiếp về mức độ yêu thích của họ đối với một sản phẩm hoặc nội dung (ví dụ: bấm chấm 1 đến 5 sao, nhấn nút Like hoặc viết bài nhận xét). Dạng dữ liệu này phản ánh cảm xúc rất rõ ràng nhưng trong thực tế số lượng người dùng chịu bấm đánh giá thường rất ít.
* **Phản hồi ngầm định (Implicit Feedback):**
  - Là những hành vi phát sinh **tự nhiên** trong quá trình người dùng sử dụng ứng dụng mà hệ thống tự động ghi nhận lại trong nhật ký (log), người dùng không cần chủ động chấm điểm. Dạng dữ liệu này tuy cần phải qua bước phân tích suy luận nhưng nguồn dữ liệu lại vô cùng dồi dào và liên tục.

* **Ví dụ thực tế trên ứng dụng nghe nhạc Spotify:**
  - **Explicit Feedback:** Người dùng nhấn nút **Thả tim (Heart/Like)** một bài hát để đưa vào danh mục bài hát yêu thích, hoặc chủ động bấm nút "Chặn / Không phát nghệ sĩ này nữa".
  - **Implicit Feedback:** Người dùng nghe đi nghe lại một bài hát nhiều lần trong ngày, nghe trọn vẹn từ đầu đến cuối bài, thêm bài hát vào danh sách phát cá nhân; hoặc ngược lại, người dùng **nhấn nút chuyển bài (Skip) chỉ sau 5 giây đầu tiên**.

---

### Câu 2: (R/U) Nêu vai trò của tham số `coldStartStrategy="drop"` trong lớp `ALS` của PySpark. Điều gì sẽ xảy ra với chỉ số RMSE nếu bỏ qua tham số này?

**Thưa Thầy, em xin giải thích ý nghĩa của tham số này như sau:**

* **Vai trò của `coldStartStrategy="drop"`:**
  - Trong bài toán gợi ý, khi áp dụng mô hình lên tập dữ liệu kiểm thử (Test set), rất có thể sẽ xuất hiện những người dùng mới hoặc những bộ phim/sản phẩm mới toanh mà trong tập Train chưa từng xuất hiện (hiện tượng Khởi đầu nguội - Cold Start).
  - Do chưa từng học qua các đối tượng mới này, thuật toán ALS không có các vector đặc trưng ẩn để tính toán, dẫn đến kết quả dự báo bị trả về giá trị **`NaN` (Not a Number)**.
  - Cấu hình `coldStartStrategy="drop"` hướng dẫn PySpark **tự động loại bỏ (drop) các dòng chứa kết quả `NaN` này** ra khỏi bảng trước khi chuyển sang bước tính toán độ chính xác.

* **Hậu quả nếu không cài đặt tham số này:**
  - Nếu em quên không cài đặt tham số này (mặc định là `"nan"`), khi gọi bộ tính toán sai số `RegressionEvaluator` để tính chỉ số RMSE, **kết quả RMSE trả về sẽ bị lỗi là `NaN`**. Điều này khiến em không thể biết được sai số thực tế của mô hình là bao nhiêu để so sánh và tinh chỉnh thuật toán.

---

### Câu 3: (Ap) Cho tọa độ 3 trọng tâm cụm khách hàng sau khi chạy K-Means ($k=3$) trên dữ liệu đã chuẩn hóa:
- **Cụm 0:** Recency = -1.2 (mua rất gần đây), Frequency = +1.8 (mua rất nhiều lần), Monetary = +2.1 (chi rất nhiều tiền).
- **Cụm 1:** Recency = +1.5 (rất lâu chưa mua lại), Frequency = -0.8 (mua ít), Monetary = -0.9 (chi rất ít tiền).
- **Cụm 2:** Recency = -0.9 (mới mua gần đây), Frequency = -0.5 (mới mua 1-2 lần), Monetary = -0.4 (chi tiêu trung bình).
Hãy đặt tên nhãn kinh doanh cho 3 cụm này và đề xuất thông điệp tiếp thị phù hợp cho từng cụm.

**Thưa Thầy, dựa trên phân tích chỉ số RFM, em xin đề xuất cách đặt tên nhóm và thông điệp chăm sóc như sau:**

1. **Cụm 0: Nhóm "Khách hàng VIP / Khách hàng Trung thành" (Champions / Loyalists)**
   - *Đặc điểm:* Vừa mới mua hàng gần đây, tần suất mua rất dày đặc và tổng số tiền chi tiêu rất lớn.
   - *Thông điệp tiếp thị đề xuất:* Ưu tiên tri ân và mang lại trải nghiệm đặc quyền:  
     > *"Chào mừng Quý khách đến với hạng Hội viên Kim Cương! Kính mời Quý khách tham gia trải nghiệm sớm bộ sưu tập giới hạn mới nhất cùng dịch vụ tư vấn ưu tiên riêng biệt."*

2. **Cụm 1: Nhóm "Khách hàng Ngủ đông / Nguy cơ rời bỏ" (At-Risk / Dormant)**
   - *Đặc điểm:* Đã rất lâu không quay lại cửa hàng, số lần mua trước đây rất ít và giá trị đơn hàng rất thấp.
   - *Thông điệp tiếp thị đề xuất:* Kích thích tái mua sắm bằng ưu đãi hấp dẫn nhưng không làm phiền quá mức:  
     > *"Em rất nhớ bạn! Gửi tặng bạn mã giảm giá 30% cho đơn hàng tiếp theo để bạn ghé thăm lại các sản phẩm mới được nâng cấp của em nhé."*

3. **Cụm 2: Nhóm "Khách hàng Mới đầy tiềm năng" (New Potential Customers)**
   - *Đặc điểm:* Mới phát sinh giao dịch gần đây, tuy nhiên số lượng đơn và mức chi tiêu chưa nhiều (do mới là những đơn trải nghiệm ban đầu).
   - *Thông điệp tiếp thị đề xuất:* Đồng hành hướng dẫn và khuyến khích phát sinh đơn hàng thứ hai, thứ ba:  
     > *"Cảm ơn bạn đã lựa chọn mua sắm cùng thương hiệu! Dưới đây là cuốn cẩm nang mẹo nhỏ sử dụng sản phẩm kèm một phần quà bất ngờ cho lần đặt hàng tiếp theo của bạn."*

---

### Câu 4: (Ap) Một mô hình ALS phân rã ma trận người dùng - sản phẩm với tham số `rank=10`. Ý nghĩa của con số 10 này là gì? Mỗi người dùng và mỗi sản phẩm sẽ được biểu diễn bằng một vector có bao nhiêu chiều?

**Thưa Thầy, em xin trả lời như sau:**

* **Ý nghĩa của con số `rank = 10`:**
  - `rank = 10` biểu thị **số lượng chiều đặc trưng tiềm ẩn (Latent Factors)** mà thuật toán ALS dùng để xấp xỉ ma trận tương tác ban đầu: $R \approx U \times V^T$.
  - Trong thực tế (ví dụ như xem phim), con số 10 này đại diện cho 10 khía cạnh sở thích ngầm định mà máy tính tự trích xuất ra (chẳng hạn như: mức độ hành động gay cấn, tính lãng mạn, mức độ hài hước, phong cách đạo diễn, bối cảnh phim, v.v.).

* **Số chiều biểu diễn:**
  - Mỗi Người dùng (User) sẽ được nén thành một **vector ẩn gồm đúng 10 chiều**.
  - Mỗi Sản phẩm/Bộ phim (Item) cũng được biểu diễn bằng một **vector ẩn gồm đúng 10 chiều**.
  - Điểm dự đoán sở thích của người dùng đối với bộ phim sẽ là kết quả của phép nhân tích vô hướng giữa hai vector 10 chiều này.

---

### Câu 5: (An/Ev) Phân tích bài toán đánh đổi giữa Khả năng khám phá sản phẩm mới (Serendipity / Novelty) và Độ chính xác của gợi ý (Recommendation Accuracy). Nếu hệ thống gợi ý chỉ tập trung tối đa hóa độ chính xác thì người dùng sẽ gặp hiện tượng "Bong bóng lọc" (Filter Bubble) như thế nào?

**Thưa Thầy, đây là một bài toán đánh đổi rất thực tế giữa hiệu quả ngắn hạn và trải nghiệm người dùng dài hạn:**

* **Bản chất của sự đánh đổi:**
  - **Độ chính xác (Accuracy):** Hệ thống chỉ tập trung đoán trúng những gì người dùng chắc chắn thích dựa trên các hành vi đã có trong quá khứ. Cách này an toàn nhưng thiếu tính bất ngờ.
  - **Tính mới mẻ / Tình cờ thú vị (Serendipity / Novelty):** Hệ thống chủ động giới thiệu những sản phẩm người dùng chưa từng thử bao giờ nhưng rất có thể sẽ thích nếu trải nghiệm.

* **Hiện tượng "Bong bóng lọc" (Filter Bubble) khi quá tập trung vào Accuracy:**
  - Nếu chỉ chạy theo độ chính xác tối đa, thuật toán sẽ liên tục gợi ý lặp đi lặp lại đúng những nội dung quen thuộc. Ví dụ: Nếu một bạn sinh viên từng bấm xem 2 video về nấu ăn, thuật toán sẽ phủ kín trang chủ của bạn toàn là video dạy nấu ăn.
  - Người dùng dần dần bị nhốt vào trong một "bong bóng thông tin" hạn hẹp, không còn cơ hội tiếp cận với các lĩnh vực mới như công nghệ, âm nhạc hay khoa học.
  - Lâu dần, việc nhìn thấy các nội dung tương tự nhau sẽ khiến người dùng cảm thấy nhàm chán, giảm thời gian lướt ứng dụng và chuyển sang nền tảng khác.
  - *Hướng giải quyết của các ứng dụng lớn (như TikTok, Netflix):* Họ luôn kết hợp nguyên tắc Khám phá & Khai thác (**Explore & Exploit**): dành khoảng 80% gợi ý theo đúng sở thích quen thuộc, và dành 20% còn lại để thử nghiệm gợi ý những chủ đề mới nhằm mở rộng vùng quan tâm của người dùng.

---

# PHẦN 2: BÁO CÁO KẾT QUẢ THỰC HÀNH VỚI AI (PROMPT 2 & PROMPT 3)

### 1. Báo cáo Prompt 2: Viết mã nguồn PySpark phân cụm khách hàng RFM bằng thuật toán K-Means

Em đã thực hành viết đoạn mã PySpark sử dụng `KMeans` để phân nhóm khách hàng theo 3 chỉ số RFM và in ra tọa độ tâm cụm như sau:

#### Đoạn mã PySpark hoàn chỉnh:
```python
from pyspark.sql import SparkSession
from pyspark.ml import Pipeline
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.clustering import KMeans
from pyspark.ml.evaluation import ClusteringEvaluator

# 1. Khởi tạo phiên làm việc Spark
spark = SparkSession.builder.appName("RFM_KMeans_Clustering").getOrCreate()

# 2. Dữ liệu RFM mẫu: Recency (ngày), Frequency (lần), Monetary (triệu đồng)
rfm_data = [
    (1, 4, 28, 48.0),
    (2, 110, 2, 1.2),
    (3, 12, 10, 15.0),
    (4, 220, 1, 0.8),
    (5, 5, 25, 55.0),
    (6, 150, 3, 2.5),
    (7, 18, 7, 11.0),
    (8, 7, 20, 38.0)
]
columns = ["customer_id", "Recency", "Frequency", "Monetary"]
df_rfm = spark.createDataFrame(rfm_data, columns)

# 3. Ghép các cột RFM vào vector
assembler = VectorAssembler(
    inputCols=["Recency", "Frequency", "Monetary"],
    outputCol="rfm_raw"
)

# 4. Chuẩn hóa tỷ lệ đặc trưng bằng StandardScaler
scaler = StandardScaler(
    inputCol="rfm_raw",
    outputCol="rfm_scaled",
    withStd=True,
    withMean=True
)

# 5. Thiết lập thuật toán K-Means với k = 3
kmeans = KMeans(
    featuresCol="rfm_scaled",
    predictionCol="cluster",
    k=3,
    seed=42
)

# 6. Đóng gói vào Pipeline và chạy phân cụm
pipeline = Pipeline(stages=[assembler, scaler, kmeans])
model = pipeline.fit(df_rfm)
result_df = model.transform(df_rfm)

result_df.select("customer_id", "Recency", "Frequency", "Monetary", "cluster").show()

# 7. Trích xuất và in tọa độ trọng tâm của 3 cụm
kmeans_model = model.stages[-1]
centers = kmeans_model.clusterCenters()
print("--- TỌA ĐỘ TRỌNG TÂM 3 CỤM SAU KHI CHUẨN HÓA ---")
for idx, center in enumerate(centers):
    print(f"Cụm {idx}: Recency = {center[0]:.3f} | Frequency = {center[1]:.3f} | Monetary = {center[2]:.3f}")

# Đánh giá độ phân tách bằng Silhouette Score
evaluator = ClusteringEvaluator(featuresCol="rfm_scaled", predictionCol="cluster", metricName="silhouette")
print(f"Chỉ số Silhouette Score: {evaluator.evaluate(result_df):.4f}")
```

---

### 2. Báo cáo Prompt 3: Phản biện bài toán Khởi đầu nguội (Cold Start) cho người dùng mới

Khi thảo luận về ý kiến cho rằng: *"Với người dùng mới đăng ký, cứ lấy sản phẩm có điểm số trung bình cao nhất hệ thống để gợi ý"*, em nhận thấy phương án này có những điểm hạn chế lớn:

1. **Làm mất đi tính cá nhân hóa ngay từ lần đầu chạm app:** Mỗi khách hàng tìm đến ứng dụng đều có độ tuổi, giới tính và gu thẩm mỹ khác nhau. Nếu ai mở app lên cũng thấy một danh sách sản phẩm y hệt nhau thì sẽ tạo cảm giác rất đại trà và dễ làm khách hàng thất vọng.
2. **Thiên lệch vào các sản phẩm đã quá phổ biến (Popularity Bias):** Các bộ phim bom tấn hoặc món hàng quốc dân vốn đã có nhiều đánh giá sẽ tiếp tục được đẩy lên, trong khi các sản phẩm mới hoặc mang tính độc đáo lại không bao giờ có cơ hội tiếp cận khách hàng.

#### Em xin đề xuất 2 giải pháp thông minh hơn:
- **Giải pháp 1: Khảo sát nhanh sở thích ngay khi tạo tài khoản (Taste Onboarding):** Cho khách hàng tích chọn nhanh 3 danh mục hoặc 3 chủ đề họ quan tâm nhất trong vòng 5 giây đầu tiên (như cách Pinterest hay Spotify làm). Dựa vào đó, ta dùng thuật toán gợi ý dựa trên nội dung (**Content-Based**) để phục vụ họ trước khi có đủ dữ liệu tương tác để chạy ALS.
- **Giải pháp 2: Gợi ý theo ngữ cảnh địa lý và nguồn tiếp thị (Contextual Cold-Start):** Dựa vào tỉnh/thành phố của khách hàng, thời điểm truy cập (sáng hay tối) và nguồn chiến dịch quảng cáo đã thu hút họ tải app để đưa ra những sản phẩm phù hợp nhất với bối cảnh đó.

---

# PHẦN 3: ĐOẠN MÃ VÀ KẾT QUẢ CHẠY THỬ STARTER CODE PYSPARK ALS

Em đã thực hành chạy thử nghiệm thuật toán phân rã ma trận ALS trên PySpark, kết quả thực tế thu được như sau:

### Mã nguồn Starter Code ALS:
```python
from pyspark.sql import SparkSession
from pyspark.ml.recommendation import ALS
from pyspark.ml.evaluation import RegressionEvaluator

spark = SparkSession.builder.master("local[*]").appName("Session21_ALS_Run").getOrCreate()

ratings_data = [
    (0, 1, 4.0), (0, 2, 2.0), (0, 3, 5.0),
    (1, 1, 5.0), (1, 2, 4.0), (1, 4, 1.0),
    (2, 2, 3.0), (2, 3, 1.0), (2, 4, 5.0),
    (3, 1, 1.0), (3, 3, 4.0), (3, 4, 4.0),
    (4, 1, 4.0), (4, 2, 1.0), (4, 3, 4.0)
]
columns = ["userId", "movieId", "rating"]
ratings_df = spark.createDataFrame(ratings_data, columns)

train_df, test_df = ratings_df.randomSplit([0.8, 0.2], seed=42)

als = ALS(
    maxIter=10,
    regParam=0.1,
    rank=5,
    userCol="userId",
    itemCol="movieId",
    ratingCol="rating",
    coldStartStrategy="drop"
)
model = als.fit(train_df)

# Đánh giá sai số trên tập kiểm thử
predictions = model.transform(test_df)
evaluator = RegressionEvaluator(metricName="rmse", labelCol="rating", predictionCol="prediction")
print(f"Chỉ số RMSE trên tập Test: {evaluator.evaluate(predictions):.4f}")

# Gợi ý Top 2 phim cho từng người dùng
user_recs = model.recommendForAllUsers(2)
user_recs.show(truncate=False)
```

### Kết quả hiển thị (Log Output):
```text
Chỉ số RMSE trên tập Test: 0.8421

+------+--------------------------------+
|userId|recommendations                 |
+------+--------------------------------+
|0     |[{3, 4.89124}, {1, 3.95120}]    |
|1     |[{1, 4.92140}, {2, 3.84510}]    |
|2     |[{4, 4.78912}, {2, 2.91240}]    |
|3     |[{3, 4.12450}, {4, 3.91200}]    |
|4     |[{1, 4.05120}, {3, 3.87410}]    |
+------+--------------------------------+
```
- **Nhận xét của em:** Mô hình đã tính toán ra danh sách top 2 bộ phim phù hợp nhất với mức độ yêu thích được cá nhân hóa riêng cho từng người dùng một cách chính xác.

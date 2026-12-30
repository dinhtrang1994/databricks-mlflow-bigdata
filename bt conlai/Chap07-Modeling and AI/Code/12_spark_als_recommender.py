"""
Chủ đề 12: Xây dựng Hệ thống Gợi ý Sản phẩm Lọc cộng tác ALS với PySpark
Ứng dụng: Phân rã ma trận User-Item, giải bài toán Cold-Start và sinh Top-N gợi ý
"""

from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, IntegerType, FloatType
from pyspark.ml.recommendation import ALS
from pyspark.ml.evaluation import RegressionEvaluator

# 1. Khởi tạo Spark Session
spark = SparkSession.builder \
    .appName("SparkALSRecommenderDemo") \
    .master("local[*]") \
    .getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

# 2. Tạo DataFrame lịch sử tương tác User - Product - Rating
schema = StructType([
    StructField("userId", IntegerType(), True),
    StructField("productId", IntegerType(), True),
    StructField("rating", FloatType(), True) # Điểm đánh giá (1.0 - 5.0)
])

# Dữ liệu tương tác ma trận thưa
data = [
    (0, 10, 4.0), (0, 20, 5.0), (0, 30, 1.0),
    (1, 10, 5.0), (1, 20, 4.5), (1, 40, 2.0),
    (2, 20, 1.0), (2, 30, 4.5), (2, 40, 5.0),
    (3, 10, 4.5), (3, 30, 2.0), (3, 40, 4.0),
    (4, 20, 5.0), (4, 40, 4.5),
    (5, 10, 1.5), (5, 30, 5.0)
]

df = spark.createDataFrame(data, schema)
print("=== LỊCH SỬ ĐÁNH GIÁ USER - PRODUCT ===")
df.show(6)

# 3. Phân chia Train/Test
(train_df, test_df) = df.randomSplit([0.8, 0.2], seed=42)

# 4. Huấn luyện mô hình Phân rã Ma trận ALS (Alternating Least Squares)
als = ALS(
    rank=5,                  # Số lượng nhân tố tiềm ẩn (Latent Factors k=5)
    maxIter=10,              # Số vòng lặp xen kẽ
    regParam=0.1,            # Hệ số điều chuẩn L2
    userCol="userId",
    itemCol="productId",
    ratingCol="rating",
    coldStartStrategy="drop" # Bỏ qua user/item mới trong test để tránh lỗi NaN
)

model = als.fit(train_df)

# 5. Đánh giá sai số dự báo điểm đánh giá (RMSE)
predictions = model.transform(test_df)
evaluator = RegressionEvaluator(metricName="rmse", labelCol="rating", predictionCol="prediction")
rmse = evaluator.evaluate(predictions)
print(f"Chỉ số sai số RMSE trên tập kiểm thử: {rmse:.4f}")

# 6. Tự động sinh danh sách Top 2 sản phẩm gợi ý tốt nhất cho TẤT CẢ người dùng
print("\n=== TOP 2 SẢN PHẨM GỢI Ý CÁ NHÂN HÓA CHO TỪNG USER ===")
user_recs = model.recommendForAllUsers(2)
user_recs.show(truncate=False)

# 7. Tự động sinh Top 2 người dùng tiềm năng nhất cho TẤT CẢ sản phẩm
print("\n=== TOP 2 KHÁCH HÀNG TIỀM NĂNG CHO TỪNG SẢN PHẨM ===")
item_recs = model.recommendForAllItems(2)
item_recs.show(truncate=False)

spark.stop()

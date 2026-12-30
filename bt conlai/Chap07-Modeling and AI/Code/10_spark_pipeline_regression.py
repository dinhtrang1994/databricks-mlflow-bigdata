"""
Chủ đề 10: Xây dựng Machine Learning Pipeline Hồi quy hoàn chỉnh với PySpark
Ứng dụng: Dự báo doanh thu bán hàng theo chi phí quảng cáo và số lượng nhân viên
"""

from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, DoubleType
from pyspark.ml import Pipeline
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.regression import LinearRegression, RandomForestRegressor
from pyspark.ml.evaluation import RegressionEvaluator

# 1. Khởi tạo Spark Session
spark = SparkSession.builder \
    .appName("SparkRegressionPipelineDemo") \
    .master("local[*]") \
    .getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

# 2. Tạo DataFrame doanh thu và ngân sách tiếp thị
schema = StructType([
    StructField("ad_budget_momo", DoubleType(), True),   # Chi phí quảng cáo (triệu VNĐ)
    StructField("store_size_sqm", DoubleType(), True),   # Diện tích cửa hàng (m2)
    StructField("staff_count", DoubleType(), True),      # Số lượng nhân viên
    StructField("monthly_revenue", DoubleType(), True)   # Doanh thu tháng (triệu VNĐ)
])

data = [
    (15.0, 80.0,  3.0, 180.0),
    (25.0, 120.0, 5.0, 260.0),
    (10.0, 50.0,  2.0, 110.0),
    (40.0, 200.0, 8.0, 420.0),
    (30.0, 150.0, 6.0, 310.0),
    (12.0, 60.0,  2.0, 130.0),
    (50.0, 250.0, 10.0, 520.0),
    (20.0, 100.0, 4.0, 210.0)
]

df = spark.createDataFrame(data, schema)
print("=== BẢNG DỮ LIỆU KINH DOANH ===")
df.show(5)

# 3. Phân chia Train/Test
(train_df, test_df) = df.randomSplit([0.75, 0.25], seed=42)

# 4. Thiết kế các Stage trong Pipeline Hồi quy
assembler = VectorAssembler(
    inputCols=["ad_budget_momo", "store_size_sqm", "staff_count"],
    outputCol="raw_features"
)

scaler = StandardScaler(
    inputCol="raw_features",
    outputCol="features",
    withStd=True,
    withMean=False
)

# Mô hình Hồi quy tuyến tính Linear Regression
lr_reg = LinearRegression(
    featuresCol="features",
    labelCol="monthly_revenue"
)

pipeline = Pipeline(stages=[assembler, scaler, lr_reg])
pipeline_model = pipeline.fit(train_df)

# 5. Dự báo trên tập kiểm thử
predictions = pipeline_model.transform(test_df)
print("\n=== KẾT QUẢ DỰ BÁO DOANH THU ===")
predictions.select("ad_budget_momo", "store_size_sqm", "monthly_revenue", "prediction").show()

# 6. Đánh giá sai số dự báo
eval_rmse = RegressionEvaluator(labelCol="monthly_revenue", predictionCol="prediction", metricName="rmse")
eval_r2   = RegressionEvaluator(labelCol="monthly_revenue", predictionCol="prediction", metricName="r2")

rmse = eval_rmse.evaluate(predictions)
r2   = eval_r2.evaluate(predictions)

print(f"Chỉ số sai số trung bình (RMSE): {rmse:.2f} triệu VNĐ")
print(f"Hệ số xác định R2 (Độ giải thích): {r2:.4f}")

spark.stop()

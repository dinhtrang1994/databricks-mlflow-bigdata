"""
Chủ đề 9: Xây dựng Machine Learning Pipeline Phân loại hoàn chỉnh với PySpark
Ứng dụng: Dự báo tỷ lệ khách hàng rời mạng viễn thông (Customer Churn Prediction)
"""

from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, IntegerType, DoubleType, StringType
from pyspark.ml import Pipeline
from pyspark.ml.feature import StringIndexer, VectorAssembler, StandardScaler
from pyspark.ml.classification import LogisticRegression, RandomForestClassifier
from pyspark.ml.evaluation import BinaryClassificationEvaluator

# 1. Khởi tạo Spark Session
spark = SparkSession.builder \
    .appName("SparkChurnPipelineDemo") \
    .master("local[*]") \
    .getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

# 2. Tạo DataFrame dữ liệu khách hàng mẫu
schema = StructType([
    StructField("age", IntegerType(), True),
    StructField("monthly_bill", DoubleType(), True),
    StructField("contract_months", IntegerType(), True),
    StructField("gender", StringType(), True),
    StructField("city", StringType(), True),
    StructField("churn", DoubleType(), True) # 1.0: Rời mạng, 0.0: Ở lại
])

data = [
    (25, 450.0, 2,  "Male",   "Hanoi",    1.0),
    (42, 890.0, 24, "Female", "Danang",   0.0),
    (31, 620.0, 12, "Male",   "HCMC",     0.0),
    (22, 380.0, 1,  "Female", "Hanoi",    1.0),
    (55, 950.0, 36, "Male",   "HCMC",     0.0),
    (28, 510.0, 6,  "Female", "Hanoi",    1.0),
    (48, 800.0, 18, "Male",   "Danang",   0.0),
    (24, 420.0, 3,  "Female", "HCMC",     1.0)
]

df = spark.createDataFrame(data, schema)
print("=== DỮ LIỆU ĐẦU VÀO THÔ ===")
df.show(5)

# 3. Phân chia tập huấn luyện và kiểm thử (Train/Test Split)
(train_df, test_df) = df.randomSplit([0.7, 0.3], seed=42)

# 4. Xây dựng các Stage trong Pipeline
# Stage 1 & 2: Mã hóa nhãn dạng chuỗi thành số nguyên
idx_gender = StringIndexer(inputCol="gender", outputCol="gender_idx", handleInvalid="keep")
idx_city   = StringIndexer(inputCol="city", outputCol="city_idx", handleInvalid="keep")

# Stage 3: Gom tất cả các cột đặc trưng thành một cột Vector duy nhất
assembler = VectorAssembler(
    inputCols=["age", "monthly_bill", "contract_months", "gender_idx", "city_idx"],
    outputCol="raw_features"
)

# Stage 4: Chuẩn hóa thang đo các đặc trưng (Zero-mean, Unit-variance)
scaler = StandardScaler(
    inputCol="raw_features",
    outputCol="features",
    withStd=True,
    withMean=False
)

# Stage 5: Thuật toán Phân loại Hồi quy Logistic
clf = LogisticRegression(
    featuresCol="features",
    labelCol="churn",
    maxIter=10,
    regParam=0.01
)

# 5. Đóng gói chuỗi Stage vào Pipeline duy nhất và Huấn luyện
pipeline = Pipeline(stages=[idx_gender, idx_city, assembler, scaler, clf])
pipeline_model = pipeline.fit(train_df)

# 6. Dự báo trên tập kiểm thử Test Set
predictions = pipeline_model.transform(test_df)
print("\n=== KẾT QUẢ DỰ BÁO PIPELINE ===")
predictions.select("age", "monthly_bill", "churn", "probability", "prediction").show(truncate=False)

# 7. Đánh giá chất lượng mô hình với chỉ số ROC-AUC
evaluator = BinaryClassificationEvaluator(
    labelCol="churn",
    rawPredictionCol="rawPrediction",
    metricName="areaUnderROC"
)
auc = evaluator.evaluate(predictions)
print(f"Chỉ số hiệu năng ROC-AUC trên tập kiểm thử: {auc:.4f}")

spark.stop()

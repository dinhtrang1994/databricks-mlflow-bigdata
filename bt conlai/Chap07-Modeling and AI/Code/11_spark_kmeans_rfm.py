"""
Chủ đề 11: Phân cụm Khách hàng K-Means theo mô hình RFM với PySpark
Ứng dụng: Phân khúc khách hàng VIP, Tiềm năng và Nguy cơ rời bỏ
"""

from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, IntegerType, DoubleType
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.clustering import KMeans
from pyspark.ml.evaluation import ClusteringEvaluator

# 1. Khởi tạo Spark Session
spark = SparkSession.builder \
    .appName("SparkKMeansRFMDemo") \
    .master("local[*]") \
    .getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

# 2. Dữ liệu hành vi RFM của khách hàng
# Recency (ngày), Frequency (lần mua/năm), Monetary (tổng chi tiêu triệu VNĐ)
schema = StructType([
    StructField("customer_id", IntegerType(), True),
    StructField("recency", DoubleType(), True),
    StructField("frequency", DoubleType(), True),
    StructField("monetary", DoubleType(), True)
])

data = [
    (101, 3.0,   45.0, 85.0), # Mới mua, Mua nhiều, Tiền nhiều -> VIP
    (102, 5.0,   38.0, 72.0), # VIP
    (103, 150.0, 2.0,  5.0),  # Lâu không mua, Ít mua -> Ngủ quên / Churn
    (104, 180.0, 1.0,  3.0),  # Ngủ quên
    (105, 12.0,  15.0, 25.0), # Khách hàng tiềm năng
    (106, 20.0,  12.0, 20.0), # Khách hàng tiềm năng
    (107, 210.0, 1.0,  2.0),  # Ngủ quên
    (108, 4.0,   50.0, 95.0)  # VIP
]

df = spark.createDataFrame(data, schema)
print("=== DỮ LIỆU RFM KHÁCH HÀNG ===")
df.show()

# 3. Gom nhóm đặc trưng và Chuẩn hóa dữ liệu
assembler = VectorAssembler(inputCols=["recency", "frequency", "monetary"], outputCol="raw_rfm")
scaler = StandardScaler(inputCol="raw_rfm", outputCol="scaled_rfm", withStd=True, withMean=True)

df_assembled = assembler.transform(df)
scaler_model = scaler.fit(df_assembled)
df_scaled = scaler_model.transform(df_assembled)

# 4. Huấn luyện thuật toán K-Means (K=3)
kmeans = KMeans(featuresCol="scaled_rfm", predictionCol="cluster", k=3, seed=42)
model = kmeans.fit(df_scaled)

# 5. Gán nhãn cụm cho từng khách hàng
predictions = model.transform(df_scaled)
print("\n=== KẾT QUẢ GÁN PHÂN KHÚC KHÁCH HÀNG ===")
predictions.select("customer_id", "recency", "frequency", "monetary", "cluster").show()

# 6. Đánh giá chất lượng cụm bằng Silhouette Score
evaluator = ClusteringEvaluator(featuresCol="scaled_rfm", predictionCol="cluster", metricName="silhouette")
silhouette = evaluator.evaluate(predictions)
print(f"Chỉ số gắn kết cụm Silhouette Score: {silhouette:.4f} (Gần +1 -> Rất tốt)")

# In tọa độ trọng tâm 3 cụm
print("\n=== TỌA ĐỘ TRỌNG TÂM 3 CỤM ===")
centers = model.clusterCenters()
for i, center in enumerate(centers):
    print(f"Cụm {i}: {center.round(2)}")

spark.stop()

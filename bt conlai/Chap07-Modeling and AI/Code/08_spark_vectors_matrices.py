"""
Chủ đề 8: Cấu trúc Dữ liệu Phân tán trong Apache Spark MLlib
Ứng dụng: Khởi tạo Dense/Sparse Vector, LabeledPoint và các loại Ma trận Phân tán
"""

from pyspark.sql import SparkSession
from pyspark.ml.linalg import Vectors
from pyspark.mllib.regression import LabeledPoint as MLLabeledPoint
from pyspark.mllib.linalg.distributed import (
    RowMatrix, IndexedRowMatrix, IndexedRow, CoordinateMatrix, MatrixEntry
)

# 1. Khởi tạo SparkSession cục bộ
spark = SparkSession.builder \
    .appName("SparkDataStructuresDemo") \
    .master("local[*]") \
    .getOrCreate()
sc = spark.sparkContext
sc.setLogLevel("ERROR")

print("=== 1. CẤU TRÚC VECTOR: DENSE VS. SPARSE ===")
# Vector kích thước 5, chỉ có 2 vị trí khác 0
dense_v = Vectors.dense([0.0, 0.0, 5.5, 0.0, 9.2])
sparse_v = Vectors.sparse(5, [2, 4], [5.5, 9.2])

print(f"Dense Vector : {dense_v}")
print(f"Sparse Vector: {sparse_v}")
print(f"Cả hai có giá trị như nhau: {dense_v.toArray() == sparse_v.toArray()}")

print("\n=== 2. CẤU TRÚC LABELEDPOINT (HỌC CÓ GIÁM SÁT) ===")
# Mẫu 1: Khách hàng nợ xấu (label=1.0)
pos_point = MLLabeledPoint(1.0, Vectors.dense([42.0, 850.0, 5.0]))
# Mẫu 2: Khách hàng tốt (label=0.0) với dữ liệu thưa
neg_point = MLLabeledPoint(0.0, Vectors.sparse(100, [5, 20], [1.0, 3.5]))
print(f"Bản ghi Dương tính: Label = {pos_point.label}, Features = {pos_point.features}")
print(f"Bản ghi Âm tính    : Label = {neg_point.label}, Features = {neg_point.features}")

print("\n=== 3. CÁC LOẠI MA TRẬN PHÂN TÁN (DISTRIBUTED MATRIX) ===")

# A. RowMatrix: RDD của các Vector (phân tích thống kê / PCA)
rows_rdd = sc.parallelize([
    Vectors.dense([1.0, 2.0, 3.0]),
    Vectors.dense([4.0, 5.0, 6.0]),
    Vectors.dense([7.0, 8.0, 9.0])
])
row_mat = RowMatrix(rows_rdd)
print(f"RowMatrix: Kích thước = {row_mat.numRows()} hàng x {row_mat.numCols()} cột")

# B. IndexedRowMatrix: RDD của IndexedRow(id, Vector) (Lưu ID User/CCCD)
indexed_rows = sc.parallelize([
    IndexedRow(1001, Vectors.dense([15.0, 0.45])),
    IndexedRow(1002, Vectors.dense([30.0, 0.15]))
])
indexed_mat = IndexedRowMatrix(indexed_rows)
print(f"IndexedRowMatrix: Số dòng gắn định danh = {indexed_mat.numRows()}")

# C. CoordinateMatrix: RDD của MatrixEntry(i, j, value) (Dành cho ma trận siêu thưa)
entries = sc.parallelize([
    MatrixEntry(0, 150, 4.5), # User 0 đánh giá Item 150 điểm 4.5
    MatrixEntry(1, 420, 5.0), # User 1 đánh giá Item 420 điểm 5.0
    MatrixEntry(2, 980, 3.0)  # User 2 đánh giá Item 980 điểm 3.0
])
coord_mat = CoordinateMatrix(entries)
print(f"CoordinateMatrix: Kích thước quy đổi = {coord_mat.numRows()} Users x {coord_mat.numCols()} Items")

# D. BlockMatrix: Chuyển đổi sang ma trận chia lưới khối để tính toán song song
block_mat = coord_mat.toBlockMatrix()
print(f"BlockMatrix: Chia thành các lưới khối con thành công!")

spark.stop()

# Course Map — Chap07: Big Data Modeling and AI

Dưới đây là kế hoạch học tập chi tiết phân bổ nội dung đề cương Chương 7 thành 4 buổi học (từ Buổi 18 đến Buổi 21) theo mô hình AI-First dành cho sinh viên năm 2 khối ngành Kinh tế, bám sát các chuẩn đầu ra (CLOs) của môn học:

## Mục tiêu học tập (CLOs)

1. **CLO 1**: Giải thích và phân biệt được các trường phái học máy (Supervised, Unsupervised, Reinforcement Learning), quy trình phát triển mô hình ML chuẩn và các kỹ thuật chống quá khớp (Overfitting/Regularization) trong bài toán kinh doanh.
2. **CLO 2**: So sánh được các nền tảng MLOps và AI trên môi trường điện toán đám mây (AWS SageMaker, Azure Machine Learning) và lựa chọn dịch vụ phù hợp với ngân sách / quy mô doanh nghiệp.
3. **CLO 3**: Thiết kế và triển khai được Machine Learning Pipeline phân tán trên Apache Spark (PySpark MLlib) để thực hiện trích xuất đặc trưng (Feature Engineering), huấn luyện và đánh giá mô hình Phân loại / Hồi quy.
4. **CLO 4**: Vận dụng được thuật toán Phân cụm (K-Means) và Hệ thống gợi ý (Collaborative Filtering - ALS) trên dữ liệu lớn để giải quyết bài toán phân khúc khách hàng và cá nhân hóa trải nghiệm thương mại điện tử.

---

## Bảng phân bổ lộ trình (Buổi 18 – Buổi 21)

| Buổi | Chủ đề (Ghi rõ Unit, từ Mục số... đến Mục số...) | CLOs | Tự học ở nhà (giờ) | Hình thức kiểm tra trên lớp | Kiến thức phụ trợ cần thiết | Ghi chú phân bổ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **18** | **[Unit 1: Mục 1.1]** Nền tảng Machine Learning & Các thuật toán kinh điển trong kinh doanh (KNN, SVM, Decision Tree, Random Forest, Regression, PCA, Overfitting & Đánh giá mô hình) | CLO 1 | ~5.0 giờ | Thảo luận tình huống (mini-case) chọn thuật toán cho bài toán thẩm định tín dụng + Quiz trắc nghiệm phân tích Overfitting/Underfitting và ma trận nhầm lẫn (Confusion Matrix). | Đại số tuyến tính cơ bản (vector, ma trận), Xác suất thống kê cơ bản (kỳ vọng, phương sai, phân phối xác suất). | Dành trọn 1 buổi xây dựng tư duy mô hình hóa dữ liệu (Model-driven thinking), hiểu rõ trade-off giữa độ chính xác (Accuracy) và tính giải thích được (Explainability). |
| **19** | **[Unit 1: Mục 1.2 & 1.3]** Nền tảng Machine Learning Cloud (AWS SageMaker, Azure ML) & Cấu trúc dữ liệu phân tán Spark MLlib (Vector, Matrix, LabeledPoint) | CLO 2, CLO 3 | ~4.5 giờ | So sánh trade-off kiến trúc (Cloud ML Managed Service vs. Tự vận hành Spark Cluster) + Vấn đáp phân biệt Dense vs. Sparse Vector và các loại Distributed Matrix. | Khái niệm Cloud Computing (IaaS/PaaS/SaaS), kiến trúc bộ nhớ phân tán Spark RDD/DataFrame. | Cầu nối giữa hệ sinh thái AI trên Cloud tiện dụng và hạ tầng dữ liệu lớn phân tán nền tảng của Apache Spark. |
| **20** | **[Unit 2: Mục 2.1 & 2.2]** Xây dựng Spark MLlib Pipeline: Tiền xử lý đặc trưng, Mô hình Phân loại (Classification) & Hồi quy (Regression) trên dữ liệu lớn | CLO 3 | ~5.5 giờ | Demo Notebook trực tiếp trên Docker: Chạy Pipeline phân loại khách hàng rời mạng (Churn Prediction) + Thuyết minh các stage Transformer, Estimator và Evaluator. | Lập trình Python cơ bản (hàm, danh sách, dict), kỹ năng truy vấn PySpark DataFrame & SQL. | Trọng tâm thực hành cốt lõi: Rèn luyện kỹ năng tự động hóa chu trình ML từ dữ liệu thô sang mô hình dự báo phục vụ quyết định kinh doanh. |
| **21** | **[Unit 2: Mục 2.3]** Phân cụm khách hàng (K-Means) & Xây dựng Hệ thống gợi ý sản phẩm (Collaborative Filtering - ALS) | CLO 4 | ~5.0 giờ | Thuyết minh sơ đồ luồng dữ liệu gợi ý (User-Item Interaction) + Trình bày kết quả phân khúc khách hàng E-commerce và chiến lược giải quyết Cold-Start. | Ma trận tương quan (Correlation Matrix), tư duy phân khúc thị trường (Customer Segmentation) trong Marketing. | Ứng dụng thực tế cao nhất của Big Data AI trong khối ngành kinh tế: Tự động hóa gợi ý sản phẩm và cá nhân hóa trải nghiệm khách hàng. |

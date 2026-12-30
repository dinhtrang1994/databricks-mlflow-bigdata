# 🍷 HƯỚNG DẪN BÀI THỰC HÀNH MLFLOW TÍCH HỢP TRÊN DATABRICKS

Dự án này hoàn thiện toàn diện bài thực hành **"Bài Thực Hành MLflow Tích Hợp Trên Databricks"**, bao gồm từ Phần 1 đến Phần 7 cùng **lời giải trọn vẹn cho cả 5 câu hỏi thực hành mở rộng**, đi kèm mã nguồn kiểm thử thực tế và báo cáo học thuật chuyên nghiệp dạng Word (.docx).

---

## 📁 Danh Mục Tệp Tin Trong Thư Mục

| Tên Tệp | Định Dạng | Mô Tả Chi Tiết |
| :--- | :---: | :--- |
| **`MLflow_Wine_Quality_Tutorial.ipynb`** | Jupyter Notebook | **Tệp chính để nộp bài hoặc import vào Databricks**. Bao gồm đầy đủ 8 phần (Phần 1 - 7 và 5 câu hỏi mở rộng), có giải thích Markdown, code cell và trực quan hóa. |
| **`MLflow_Wine_Quality_Tutorial.py`** | Databricks Source | Tệp mã nguồn Python chuẩn Databricks (phân tách cell bằng `# COMMAND ----------`), sẵn sàng import vào Databricks Workspace nếu cần định dạng `.py`. |
| **`main_mlflow_pipeline.py`** | Python Script | Pipeline tự động hóa độc lập, có thể chạy trực tiếp bằng dòng lệnh (`python main_mlflow_pipeline.py`) để sinh toàn bộ metrics, model, artifacts. |
| **`Bao_Cao_Thuc_Hanh_MLflow.docx`** | Microsoft Word | **Báo cáo học thuật hoàn chỉnh** có trang bìa, mục lục, bảng số liệu đối chứng, biểu đồ trực quan (Correlation, Confusion Matrix, ROC-AUC) và phân tích sâu 5 câu hỏi. |
| **`artifacts_output/`** | Directory | Chứa các đồ thị và file tổng kết thực nghiệm (`confusion_matrix.png`, `roc_curve.png`, `correlation_matrix.png`, `final_experiment_results.csv`). |
| **`mlflow.db`** | SQLite Database | Cơ sở dữ liệu lưu vết toàn bộ experiments, runs, parameters, metrics, và model registry cục bộ. |

---

## 🚀 Hướng Dẫn Sử Dụng & Nộp Bài

### Cách 1: Import vào Databricks Workspace (Khuyên Dùng Để Nộp Bài / Trình Bày)
1. Đăng nhập vào tài khoản **Databricks Workspace**.
2. Tại thanh điều hướng bên trái, chọn **Workspace** $\rightarrow$ thư mục người dùng của bạn (hoặc thư mục Shared).
3. Nhấp vào dấu **Mũi tên xuống (Dropdown)** bên cạnh tên thư mục $\rightarrow$ chọn **Import**.
4. Chọn tải lên tệp:
   - Cách A: Chọn tệp **`MLflow_Wine_Quality_Tutorial.ipynb`**
   - Cách B: Hoặc chọn tệp **`MLflow_Wine_Quality_Tutorial.py`**
5. Gắn Notebook vào một Compute Cluster (Databricks Runtime 13.x ML hoặc mới hơn).
6. Nhấp **Run All** để chạy toàn bộ quy trình từ đầu đến cuối.

### Cách 2: Chạy trực tiếp trên máy tính cá nhân (Local / VS Code / Jupyter Lab)
1. Cài đặt các thư viện phụ thuộc (nếu chưa có):
   ```bash
   pip install mlflow hyperopt scikit-learn pandas numpy matplotlib seaborn xgboost lightgbm
   ```
2. Chạy pipeline tự động:
   ```bash
   python main_mlflow_pipeline.py
   ```
3. Khởi động giao diện trực quan **MLflow UI** để xem các thí nghiệm:
   ```bash
   mlflow ui --backend-store-uri sqlite:///mlflow.db
   ```
   Mở trình duyệt truy cập: `http://localhost:5000`

---

## 📊 Bảng Tổng Kết Kết Quả Thực Nghiệm Đối Chứng

Dưới đây là kết quả đo lường thực tế trên tập kiểm thử (Test Set, 320 mẫu):

| Thuật Toán & Phương Pháp | Accuracy | F1-Score | Precision | Recall | Đánh Giá & Điểm Nhấn |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Decision Tree (Baseline)** | 89.06% | 63.16% | 57.69% | 69.77% | Mô hình cơ sở đơn cây, dễ bị overfitting |
| **Random Forest (Baseline)** | 93.44% | 70.42% | 89.29% | 58.14% | Precision cao nhưng Recall thấp (bỏ sót 41.8% rượu ngon) |
| **Decision Tree (Hyperopt Tuned)** | 92.50% | 72.09% | 72.09% | 72.09% | Cải thiện F1 đáng kể sau khi tối ưu siêu tham số |
| **Random Forest (Expanded Space + Weights)** | **94.38%** | **76.92%** | **85.71%** | **69.77%** | **★ TỐT NHẤT TOÀN DIỆN (Được gán làm Champion Model)** |
| **XGBoost Classifier** | 91.88% | 70.45% | 68.89% | 72.09% | Cân bằng tốt giữa Precision và Recall |
| **LightGBM Classifier** | 92.19% | 73.12% | 68.00% | **79.07%** | **★ RECALL CAO NHẤT (Bắt trúng gần 80% rượu chất lượng cao)** |

---

## 🎯 Tóm Tắt Lời Giải 5 Câu Hỏi Thực Hành Mở Rộng

1. **Câu 1 (Mở rộng Search Space Hyperopt & Balanced Weights):**
   - *Phát hiện:* Dữ liệu gốc bị mất cân bằng lớp (chỉ 13.5% rượu đạt chuẩn $\ge 7$).
   - *Giải pháp:* Mở rộng `n_estimators` lên 300, `max_depth` lên 30 và tích hợp `class_weight='balanced'`.
   - *Kết quả:* F1-Score tăng mạnh từ **70.42%** lên **76.92%** (+6.5% tuyệt đối), Recall tăng từ **58.14%** lên **69.77%**.
2. **Câu 2 (Feature Engineering):**
   - *Giải pháp:* Tạo 5 đặc trưng hóa học mới: `total_acidity`, `bound_sulfur_dioxide`, `alcohol_density_ratio`, `sulphates_acid_ratio`, `free_sulfur_ratio`.
   - *Kết quả:* Giúp hiểu sâu hơn về mối quan hệ giữa các thành phần hóa lý, đạt Accuracy 92.19%.
3. **Câu 3 (Thử nghiệm XGBoost & LightGBM):**
   - *Kết quả:* LightGBM đạt F1 = **73.12%** và Recall = **79.07%**, vượt trội so với baseline Random Forest trong việc phát hiện rượu ngon.
4. **Câu 4 (Tạo & Log Artifacts vào MLflow):**
   - *Giải pháp:* Tự động vẽ và xuất file `confusion_matrix.png` và `roc_curve.png` (ROC-AUC = **0.902**).
   - *Log Artifacts:* Sử dụng `mlflow.log_artifact()` để lưu trữ trực tiếp vào Run trên MLflow.
5. **Câu 5 (Cơ chế Model Aliasing Champion/Challenger):**
   - *Giải pháp:* Sử dụng `MlflowClient.set_registered_model_alias()`.
   - *Phân bổ:* Phiên bản Random Forest tối ưu được cấp alias `@champion`, phiên bản ứng viên được cấp alias `@challenger`.
   - *Suy luận:* Nạp mô hình trực tiếp qua `models:/wine_quality_classifier@champion`.

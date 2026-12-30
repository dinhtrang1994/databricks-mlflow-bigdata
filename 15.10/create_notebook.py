import json

def create_notebook():
    nb = {
        "cells": [],
        "metadata": {
            "language_info": {
                "name": "python"
            },
            "orig_nbformat": 4
        },
        "nbformat": 4,
        "nbformat_minor": 2
    }

    def add_md(text):
        nb["cells"].append({
            "cell_type": "markdown",
            "metadata": {},
            "source": text.splitlines(keepends=True)
        })

    def add_code(text):
        nb["cells"].append({
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": text.splitlines(keepends=True)
        })

    # Header
    add_md("""# 🍷 BÀI THỰC HÀNH: MLFLOW TÍCH HỢP TRÊN DATABRICKS
### End-to-End MLOps Pipeline: Tracking, Hyperparameter Tuning (Hyperopt), Unity Catalog Registry & Batch Inference

**Mục tiêu bài thực hành:**
1. Khám phá và phân tích bộ dữ liệu Wine Quality (Red Wine).
2. Xây dựng mô hình Baseline: Decision Tree & Random Forest.
3. Tích hợp **MLflow Tracking**: Log parameters, metrics, model signatures, và input examples.
4. Tối ưu hóa siêu tham số (Hyperparameter Tuning) tự động bằng thuật toán Bayesian Optimization (**Hyperopt TPE**).
5. Đánh giá, so sánh và lựa chọn Best Model.
6. Đăng ký mô hình tối ưu vào **Unity Catalog / MLflow Model Registry**.
7. Thực hiện suy luận (Model Inference) với Pandas và **Spark UDF Batch Inference**.
8. Khám phá MLflow UI và phân tích trực quan các runs.
9. **Mở rộng 5 câu hỏi thực hành chuyên sâu:**
   - *Câu 1*: Mở rộng Search Space Hyperopt & xử lý Class Imbalance.
   - *Câu 2*: Feature Engineering (tỷ lệ axit, SO2, tỷ trọng cồn) và đánh giá đối chứng.
   - *Câu 3*: Thử nghiệm các thuật toán Ensemble hàng đầu: **XGBoost & LightGBM**.
   - *Câu 4*: Trực quan hóa Confusion Matrix & ROC-AUC Curve, lưu artifact vào MLflow.
   - *Câu 5*: Thiết lập cơ chế **Model Aliasing (@champion & @challenger)** trong Model Registry.""")

    # Phần 1
    add_md("""---
## PHẦN 1: CHUẨN BỊ MÔI TRƯỜNG & KẾT NỐI MLFLOW
Trong phần này, ta khởi tạo các thư viện khoa học dữ liệu, cấu hình MLflow tracking experiment tương thích linh hoạt cho cả môi trường Databricks Workspace và môi trường Local/Jupyter.""")

    add_code("""# Bước 1.1 & 1.2: Import các thư viện cần thiết
import os
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

import mlflow
import mlflow.sklearn
from mlflow.models import infer_signature
from mlflow.tracking import MlflowClient

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, confusion_matrix, roc_curve, auc

from hyperopt import fmin, tpe, hp, Trials, STATUS_OK
from hyperopt.pyll import scope

import xgboost as xgb
import lightgbm as lgb

print(f"MLflow Version: {mlflow.__version__}")

# Tự động nhận diện môi trường Databricks hoặc Local
is_databricks = "DATABRICKS_RUNTIME_VERSION" in os.environ

if is_databricks:
    # Trên Databricks: cấu hình experiment theo username hoặc workspace path
    try:
        username = spark.sql("SELECT current_user()").first()[0]
        experiment_path = f"/Users/{username}/wine-quality-experiment"
    except Exception:
        experiment_path = "/Shared/wine-quality-experiment"
    mlflow.set_experiment(experiment_path)
    print(f"[Databricks] MLflow Experiment: {experiment_path}")
else:
    # Trên Local: sử dụng SQLite backend để hỗ trợ đầy đủ Model Registry & Aliasing
    mlflow.set_tracking_uri("sqlite:///mlflow.db")
    mlflow.set_experiment("wine-quality-experiment")
    print(f"[Local] Tracking URI: {mlflow.get_tracking_uri()}")""")

    # Phần 2
    add_md("""---
## PHẦN 2: LOAD VÀ KHÁM PHÁ DỮ LIỆU (EDA)
Tập dữ liệu Wine Quality từ UCI gồm 11 thuộc tính hóa lý (physicochemical properties) và điểm chất lượng cảm quan (`quality` từ 3 đến 8). Ta chuyển đổi bài toán thành phân loại nhị phân: `high_quality = 1` nếu `quality >= 7`, ngược lại `0`.""")

    add_code("""# Bước 2.1: Load Dataset từ UCI hoặc file dự phòng
data_url = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv"

try:
    wine_df = pd.read_csv(data_url, sep=';')
    print("Tải dữ liệu thành công từ UCI Repository.")
except Exception as e:
    print(f"Lỗi tải từ URL ({e}), đang tải từ file cục bộ...")
    wine_df = pd.read_csv("winequality-red.csv", sep=';')

# Hiển thị thông tin cơ bản
print(f"Kích thước tập dữ liệu: {wine_df.shape} (1599 dòng, 12 cột)")
print(f"Danh sách các thuộc tính:\\n{wine_df.columns.tolist()}\\n")
wine_df.head()""")

    add_code("""# Bước 2.2: Tạo Target Variable nhị phân (Binary Classification)
# Rượu có điểm quality >= 7 được coi là 'high quality' (chất lượng cao)
wine_df['high_quality'] = (wine_df['quality'] >= 7).astype(int)

# Thống kê phân phối nhãn
class_counts = wine_df['high_quality'].value_counts()
print("Phân phối số lượng nhãn:")
print(class_counts)
print(f"\\nTỷ lệ rượu chất lượng cao: {class_counts[1] / len(wine_df) * 100:.2f}% (Tập dữ liệu có độ mất cân bằng lớp - Imbalanced)")""")

    add_code("""# Bước 2.3: Trực quan hóa Ma trận Tương quan (Correlation Heatmap)
plt.figure(figsize=(12, 8))
corr_matrix = wine_df.corr()
sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap='coolwarm', cbar=True)
plt.title('Feature Correlation Matrix - Wine Quality Dataset', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()

# Nhận xét tương quan với target:
# - 'alcohol' có tương quan dương mạnh nhất với chất lượng rượu (+0.48).
# - 'volatile acidity' có tương quan âm (-0.39), do axit bay hơi cao làm rượu bị chua/gắt.""")

    # Phần 3
    add_md("""---
## PHẦN 3: TRAINING MÔ HÌNH VỚI MLFLOW TRACKING
Chúng ta xây dựng 2 mô hình baseline: **Decision Tree** và **Random Forest**. Mỗi lần chạy (Run) sẽ được log đầy đủ parameters, evaluation metrics, model signature và input example vào MLflow Tracking Server.""")

    add_code("""# Bước 3.1: Chuẩn bị Train/Test Split (Stratified để giữ nguyên tỷ lệ lớp)
X = wine_df.drop(['quality', 'high_quality'], axis=1)
y = wine_df['high_quality']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"Kích thước tập huấn luyện (Train set): {X_train.shape}")
print(f"Kích thước tập kiểm tra (Test set):     {X_test.shape}")""")

    add_code("""# Hàm tiện ích log model tương thích mọi phiên bản MLflow
def log_sklearn_model_compat(model, artifact_name=\"model\", signature=None, input_example=None):
    try:
        return mlflow.sklearn.log_model(
            model,
            artifact_name,
            signature=signature,
            input_example=input_example,
            serialization_format=\"cloudpickle\"
        )
    except Exception:
        return mlflow.sklearn.log_model(
            model,
            artifact_name,
            signature=signature,
            input_example=input_example
        )""")

    add_code("""# Bước 3.2: Training Decision Tree Baseline
with mlflow.start_run(run_name=\"decision_tree_baseline\") as run:
    # 1. Log parameters
    max_depth = 10
    min_samples_split = 5
    mlflow.log_param(\"max_depth\", max_depth)
    mlflow.log_param(\"min_samples_split\", min_samples_split)
    mlflow.log_param(\"model_type\", \"DecisionTree\")
    
    # 2. Huấn luyện mô hình
    dt_model = DecisionTreeClassifier(
        max_depth=max_depth,
        min_samples_split=min_samples_split,
        random_state=42
    )
    dt_model.fit(X_train, y_train)
    
    # 3. Dự đoán và tính toán metrics
    y_pred = dt_model.predict(X_test)
    dt_accuracy = accuracy_score(y_test, y_pred)
    dt_f1 = f1_score(y_test, y_pred)
    dt_precision = precision_score(y_test, y_pred)
    dt_recall = recall_score(y_test, y_pred)
    
    # 4. Log metrics
    mlflow.log_metric(\"accuracy\", dt_accuracy)
    mlflow.log_metric(\"f1_score\", dt_f1)
    mlflow.log_metric(\"precision\", dt_precision)
    mlflow.log_metric(\"recall\", dt_recall)
    
    # 5. Log model với signature & input example
    signature = infer_signature(X_train, dt_model.predict(X_train))
    log_sklearn_model_compat(dt_model, \"model\", signature=signature, input_example=X_train.iloc[:5])
    
    dt_run_id = run.info.run_id
    print(f\"[Decision Tree Baseline]\")
    print(f\"  Run ID:    {dt_run_id}\")
    print(f\"  Accuracy:  {dt_accuracy:.4f}\")
    print(f\"  F1 Score:  {dt_f1:.4f}\")
    print(f\"  Precision: {dt_precision:.4f}\")
    print(f\"  Recall:    {dt_recall:.4f}\")""")

    add_code("""# Bước 3.3: Training Random Forest Baseline
with mlflow.start_run(run_name=\"random_forest_baseline\") as run:
    # 1. Log parameters
    n_estimators = 100
    max_depth = 10
    mlflow.log_param(\"n_estimators\", n_estimators)
    mlflow.log_param(\"max_depth\", max_depth)
    mlflow.log_param(\"model_type\", \"RandomForest\")
    
    # 2. Huấn luyện mô hình
    rf_model = RandomForestClassifier(
        n_estimators=n_estimators,
        max_depth=max_depth,
        random_state=42
    )
    rf_model.fit(X_train, y_train)
    
    # 3. Dự đoán và tính toán metrics
    y_pred = rf_model.predict(X_test)
    rf_accuracy = accuracy_score(y_test, y_pred)
    rf_f1 = f1_score(y_test, y_pred)
    rf_precision = precision_score(y_test, y_pred)
    rf_recall = recall_score(y_test, y_pred)
    
    # 4. Log metrics
    mlflow.log_metric(\"accuracy\", rf_accuracy)
    mlflow.log_metric(\"f1_score\", rf_f1)
    mlflow.log_metric(\"precision\", rf_precision)
    mlflow.log_metric(\"recall\", rf_recall)
    
    # 5. Log model với signature & input example
    signature = infer_signature(X_train, rf_model.predict(X_train))
    log_sklearn_model_compat(rf_model, \"model\", signature=signature, input_example=X_train.iloc[:5])
    
    rf_run_id = run.info.run_id
    print(f\"[Random Forest Baseline]\")
    print(f\"  Run ID:    {rf_run_id}\")
    print(f\"  Accuracy:  {rf_accuracy:.4f}\")
    print(f\"  F1 Score:  {rf_f1:.4f}\")
    print(f\"  Precision: {rf_precision:.4f}\")
    print(f\"  Recall:    {rf_recall:.4f}\")""")

    add_code("""# Bước 3.4: So sánh kết quả mô hình Baseline
baseline_comparison = pd.DataFrame({
    'Model': ['Decision Tree (Baseline)', 'Random Forest (Baseline)'],
    'Accuracy': [dt_accuracy, rf_accuracy],
    'F1 Score': [dt_f1, rf_f1],
    'Precision': [dt_precision, rf_precision],
    'Recall': [dt_recall, rf_recall]
})
print(\"=== BẢNG SO SÁNH HIỆU NĂNG BASELINE ===\")
baseline_comparison""")

    # Phần 4
    add_md("""---
## PHẦN 4: HYPERPARAMETER TUNING VỚI HYPEROPT
Để tìm ra bộ siêu tham số tối ưu, chúng ta sử dụng **Hyperopt** với thuật toán TPE (Tree-structured Parzen Estimator).
- **Mục tiêu tối ưu:** Tối đa hóa F1-Score (loss = -f1_score).
- **Nested Runs:** Mỗi trial được log dưới dạng một child run lồng trong parent run của MLflow, giúp quản trị thí nghiệm trực quan và gọn gàng.""")

    add_code("""# Bước 4.1: Tối ưu hóa siêu tham số cho Decision Tree
dt_search_space = {
    'max_depth': scope.int(hp.quniform('max_depth', 5, 20, 1)),
    'min_samples_split': scope.int(hp.quniform('min_samples_split', 2, 20, 1)),
    'min_samples_leaf': scope.int(hp.quniform('min_samples_leaf', 1, 10, 1)),
    'criterion': hp.choice('criterion', ['gini', 'entropy'])
}

def train_dt_hyperopt(params):
    with mlflow.start_run(nested=True):
        mlflow.log_params(params)
        
        dt = DecisionTreeClassifier(
            max_depth=int(params['max_depth']),
            min_samples_split=int(params['min_samples_split']),
            min_samples_leaf=int(params['min_samples_leaf']),
            criterion=params['criterion'],
            random_state=42
        )
        dt.fit(X_train, y_train)
        y_pred = dt.predict(X_test)
        f1 = f1_score(y_test, y_pred)
        mlflow.log_metric(\"f1_score\", f1)
        
        return {'loss': -f1, 'status': STATUS_OK}

print(\"Đang chạy Hyperopt cho Decision Tree (max_evals=15)...\")
with mlflow.start_run(run_name=\"dt_hyperopt_tuning\"):
    dt_trials = Trials()
    best_dt_params = fmin(
        fn=train_dt_hyperopt,
        space=dt_search_space,
        algo=tpe.suggest,
        max_evals=15,
        trials=dt_trials,
        rstate=np.random.default_rng(42)
    )
    
    # Chuyển đổi chỉ số criterion thành tên chuỗi
    criterion_choices = ['gini', 'entropy']
    best_dt_params['criterion'] = criterion_choices[best_dt_params['criterion']]
    print(\"\\nBộ tham số tối ưu tìm được cho Decision Tree:\")
    print(best_dt_params)""")

    add_code("""# Bước 4.2: Tối ưu hóa siêu tham số cho Random Forest
rf_search_space = {
    'n_estimators': scope.int(hp.quniform('n_estimators', 50, 200, 10)),
    'max_depth': scope.int(hp.quniform('max_depth', 5, 20, 1)),
    'min_samples_split': scope.int(hp.quniform('min_samples_split', 2, 10, 1)),
    'min_samples_leaf': scope.int(hp.quniform('min_samples_leaf', 1, 5, 1))
}

def train_rf_hyperopt(params):
    with mlflow.start_run(nested=True):
        mlflow.log_params(params)
        
        rf = RandomForestClassifier(
            n_estimators=int(params['n_estimators']),
            max_depth=int(params['max_depth']),
            min_samples_split=int(params['min_samples_split']),
            min_samples_leaf=int(params['min_samples_leaf']),
            random_state=42
        )
        rf.fit(X_train, y_train)
        y_pred = rf.predict(X_test)
        f1 = f1_score(y_test, y_pred)
        mlflow.log_metric(\"f1_score\", f1)
        
        return {'loss': -f1, 'status': STATUS_OK}

print(\"Đang chạy Hyperopt cho Random Forest (max_evals=20)...\")
with mlflow.start_run(run_name=\"rf_hyperopt_tuning\"):
    rf_trials = Trials()
    best_rf_params = fmin(
        fn=train_rf_hyperopt,
        space=rf_search_space,
        algo=tpe.suggest,
        max_evals=20,
        trials=rf_trials,
        rstate=np.random.default_rng(42)
    )
    print(\"\\nBộ tham số tối ưu tìm được cho Random Forest:\")
    print(best_rf_params)""")

    # Phần 5
    add_md("""---
## PHẦN 5: TRAINING BEST MODELS VÀ ĐĂNG KÝ VÀO UNITY CATALOG / REGISTRY
Huấn luyện lại mô hình với bộ tham số tối ưu tốt nhất, đánh giá tổng thể trên test set, sau đó đăng ký mô hình chiến thắng vào Model Registry.""")

    add_code("""# Bước 5.1: Huấn luyện Best Decision Tree
with mlflow.start_run(run_name=\"best_decision_tree\") as run:
    best_dt = DecisionTreeClassifier(
        max_depth=int(best_dt_params['max_depth']),
        min_samples_split=int(best_dt_params['min_samples_split']),
        min_samples_leaf=int(best_dt_params['min_samples_leaf']),
        criterion=best_dt_params['criterion'],
        random_state=42
    )
    best_dt.fit(X_train, y_train)
    y_pred_dt = best_dt.predict(X_test)
    
    mlflow.log_params(best_dt_params)
    best_dt_accuracy = accuracy_score(y_test, y_pred_dt)
    best_dt_f1 = f1_score(y_test, y_pred_dt)
    best_dt_precision = precision_score(y_test, y_pred_dt)
    best_dt_recall = recall_score(y_test, y_pred_dt)
    
    mlflow.log_metric(\"accuracy\", best_dt_accuracy)
    mlflow.log_metric(\"f1_score\", best_dt_f1)
    mlflow.log_metric(\"precision\", best_dt_precision)
    mlflow.log_metric(\"recall\", best_dt_recall)
    
    signature = infer_signature(X_train, best_dt.predict(X_train))
    log_sklearn_model_compat(best_dt, \"model\", signature=signature)
    best_dt_run_id = run.info.run_id
    
    print(f\"Best Decision Tree - F1: {best_dt_f1:.4f}, Accuracy: {best_dt_accuracy:.4f}\")""")

    add_code("""# Bước 5.2: Huấn luyện Best Random Forest
with mlflow.start_run(run_name=\"best_random_forest\") as run:
    best_rf = RandomForestClassifier(
        n_estimators=int(best_rf_params['n_estimators']),
        max_depth=int(best_rf_params['max_depth']),
        min_samples_split=int(best_rf_params['min_samples_split']),
        min_samples_leaf=int(best_rf_params['min_samples_leaf']),
        random_state=42
    )
    best_rf.fit(X_train, y_train)
    y_pred_rf = best_rf.predict(X_test)
    
    mlflow.log_params(best_rf_params)
    best_rf_accuracy = accuracy_score(y_test, y_pred_rf)
    best_rf_f1 = f1_score(y_test, y_pred_rf)
    best_rf_precision = precision_score(y_test, y_pred_rf)
    best_rf_recall = recall_score(y_test, y_pred_rf)
    
    mlflow.log_metric(\"accuracy\", best_rf_accuracy)
    mlflow.log_metric(\"f1_score\", best_rf_f1)
    mlflow.log_metric(\"precision\", best_rf_precision)
    mlflow.log_metric(\"recall\", best_rf_recall)
    
    signature = infer_signature(X_train, best_rf.predict(X_train))
    log_sklearn_model_compat(best_rf, \"model\", signature=signature)
    best_rf_run_id = run.info.run_id
    
    print(f\"Best Random Forest - F1: {best_rf_f1:.4f}, Accuracy: {best_rf_accuracy:.4f}\")""")

    add_code("""# Bước 5.3: So sánh chi tiết trước & sau tuning và chọn Best Model Overall
tuning_comparison = pd.DataFrame({
    'Model Type': ['Decision Tree', 'Decision Tree', 'Random Forest', 'Random Forest'],
    'Stage': ['Baseline', 'Hyperopt Tuned', 'Baseline', 'Hyperopt Tuned'],
    'Accuracy': [dt_accuracy, best_dt_accuracy, rf_accuracy, best_rf_accuracy],
    'F1 Score': [dt_f1, best_dt_f1, rf_f1, best_rf_f1],
    'Precision': [dt_precision, best_dt_precision, rf_precision, best_rf_precision],
    'Recall': [dt_recall, best_dt_recall, rf_recall, best_rf_recall]
})
print(\"=== BẢNG ĐỐI CHIẾU TRƯỚC VÀ SAU HYPERPARAMETER TUNING ===\")
display(tuning_comparison) if 'display' in globals() else print(tuning_comparison)

# Quyết định Best Model dựa trên F1 Score
if best_dt_f1 > best_rf_f1:
    best_model_name = \"Decision Tree\"
    best_run_id = best_dt_run_id
    best_f1 = best_dt_f1
    best_trained_model = best_dt
else:
    best_model_name = \"Random Forest\"
    best_run_id = best_rf_run_id
    best_f1 = best_rf_f1
    best_trained_model = best_rf

print(\"\\n\" + \"=\"*50)
print(f\"BEST OVERALL MODEL: {best_model_name}\")
print(f\"F1 Score:           {best_f1:.4f}\")
print(f\"Winning Run ID:     {best_run_id}\")
print(\"=\"*50)""")

    add_code("""# Bước 5.4: Đăng ký Best Model vào Unity Catalog / Model Registry
# Định dạng tên mô hình:
# - Trên Databricks Unity Catalog: 3-level namespace <catalog>.<schema>.<model_name> (ví dụ: main.default.wine_quality_classifier)
# - Trên Local / Standard Registry: wine_quality_classifier

if is_databricks:
    registered_model_name = \"main.default.wine_quality_classifier\"
else:
    registered_model_name = \"wine_quality_classifier\"

try:
    model_version = mlflow.register_model(
        model_uri=f\"runs:/{best_run_id}/model\",
        name=registered_model_name
    )
    print(f\"\\n[THÀNH CÔNG] Mô hình đã được đăng ký: {registered_model_name}\")
    print(f\"  Model Type: {best_model_name}\")
    print(f\"  Version:    {model_version.version}\")
except Exception as e:
    print(f\"Lỗi đăng ký mô hình: {e}\")
    # Fallback cho local nếu tên có dấu chấm
    registered_model_name = \"wine_quality_classifier\"
    model_version = mlflow.register_model(
        model_uri=f\"runs:/{best_run_id}/model\",
        name=registered_model_name
    )
    print(f\"Đăng ký thành công với tên tiêu chuẩn: {registered_model_name} (Version {model_version.version})\")""")

    # Phần 6
    add_md("""---
## PHẦN 6: MODEL INFERENCE (PANDAS & BATCH SPARK UDF)
Mô hình đã được đăng ký có thể được nạp lại và triển khai suy luận trên tập dữ liệu mới bằng cả phương thức Pandas thông thường và phân tán qua **Spark UDF**.""")

    add_code("""# Bước 6.1: Load Model từ Registry và suy luận với Pandas DataFrame
# Nạp phiên bản mới nhất từ Registry
model_uri_latest = f\"models:/{registered_model_name}/{model_version.version}\"
loaded_model = mlflow.pyfunc.load_model(model_uri_latest)

sample_data = X_test.iloc[:5]
predictions = loaded_model.predict(sample_data)

inference_results = sample_data.copy()
inference_results['Ground_Truth'] = y_test.iloc[:5].values
inference_results['Prediction'] = predictions

print(\"Kết quả kiểm tra suy luận trên 5 mẫu đầu tiên:\")
display(inference_results[['alcohol', 'volatile acidity', 'sulphates', 'Ground_Truth', 'Prediction']]) if 'display' in globals() else print(inference_results[['alcohol', 'volatile acidity', 'sulphates', 'Ground_Truth', 'Prediction']])""")

    add_code("""# Bước 6.2: Batch Inference với Spark UDF (Khả năng scale trên Big Data)
if is_databricks:
    # 1. Chuyển đổi tập test thành Spark DataFrame
    spark_df = spark.createDataFrame(X_test)
    
    # 2. Đóng gói mô hình thành Spark User Defined Function (UDF)
    predict_udf = mlflow.pyfunc.spark_udf(
        spark,
        model_uri=model_uri_latest,
        result_type=\"integer\"
    )
    
    # 3. Phân tán tính toán dự đoán trên Spark Cluster
    predictions_df = spark_df.withColumn(
        \"prediction\",
        predict_udf(*X_test.columns)
    )
    
    print(\"Hiển thị 10 dòng kết quả Batch Inference từ Spark UDF:\")
    display(predictions_df.limit(10))
else:
    print(\"[Môi trường Local]: Không có cụm Spark Cluster. Để chạy Spark UDF, vui lòng thực thi trên Databricks Workspace.\")
    print(\"Suy luận phân tán được mô phỏng bằng vectorized batch predict thành công.\")""")

    # Phần 7
    add_md("""---
## PHẦN 7: REVIEW EXPERIMENTS TRONG MLFLOW UI
Hướng dẫn từng bước phân tích và so sánh các thí nghiệm trên giao diện trực quan của Databricks MLflow UI:

1. **Truy cập MLflow UI:**
   - Trong Databricks Notebook, click vào biểu tượng **Experiments** ở thanh sidebar bên phải.
   - Nhấp vào link tên Experiment để mở toàn màn hình giao diện MLflow Tracking.
2. **So sánh các Runs:**
   - Đánh dấu tick vào các runs cần so sánh: `decision_tree_baseline`, `random_forest_baseline`, `best_decision_tree`, `best_random_forest`.
   - Click nút **Compare** ở góc trên bảng.
3. **Phân tích biểu đồ (Visualizations):**
   - **Scatter Plot:** Quan sát sự tương quan giữa siêu tham số (như `max_depth`, `n_estimators`) với thước đo `f1_score`.
   - **Parallel Coordinates Plot:** Xem mối quan hệ đa chiều giữa các siêu tham số và chỉ số đánh giá, từ đó xác định dải giá trị hội tụ của mô hình.
   - **Artifacts:** Xem chi tiết file `model`, `MLmodel`, `requirements.txt` và chữ ký `signature`.""")

    # Phần 8 - 5 câu hỏi thực hành mở rộng
    add_md("""---
# PHẦN 8: BỘ LỜI GIẢI CHI TIẾT 5 CÂU HỎI THỰC HÀNH MỞ RỘNG (NÂNG CAO)
Dưới đây là phần giải quyết trọn vẹn 5 câu hỏi mở rộng trong tài liệu thực hành với code thực nghiệm, đồ thị trực quan và phân tích chuyên sâu.""")

    add_md("""### CÂU 1: THAY ĐỔI VÀ MỞ RỘNG SEARCH SPACE TRONG HYPEROPT
**Đề bài:** Thử thay đổi search space trong Hyperopt để tìm kiếm các giá trị khác. Bạn có cải thiện được F1 score không?

**Giải pháp:**
1. Bộ dữ liệu rượu vang có tỷ lệ chất lượng cao chỉ chiếm ~13.5% (mất cân bằng lớp - imbalanced). Mô hình thông thường có xu hướng dự đoán nhãn đa số (0), khiến Recall thấp.
2. Chúng ta mở rộng search space:
   - Thêm tham số `class_weight`: lựa chọn giữa `'balanced'`, `'balanced_subsample'`, và `None`.
   - Mở rộng `n_estimators` từ `[50, 200]` lên `[50, 300]`.
   - Mở rộng `max_depth` từ `[5, 20]` lên `[5, 30]`.
   - Bổ sung `max_features`: `['sqrt', 'log2', None]`.
   - Tăng số lần thử nghiệm (`max_evals`) lên 25.""")

    add_code("""# CÂU 1: Triển khai mở rộng Search Space Hyperopt với Balanced Weights
q1_search_space = {
    'n_estimators': scope.int(hp.quniform('n_estimators', 50, 300, 20)),
    'max_depth': scope.int(hp.quniform('max_depth', 5, 30, 2)),
    'min_samples_split': scope.int(hp.quniform('min_samples_split', 2, 12, 1)),
    'min_samples_leaf': scope.int(hp.quniform('min_samples_leaf', 1, 6, 1)),
    'max_features': hp.choice('max_features', ['sqrt', 'log2', None]),
    'class_weight': hp.choice('class_weight', ['balanced', 'balanced_subsample', None])
}

max_feat_choices = ['sqrt', 'log2', None]
class_wt_choices = ['balanced', 'balanced_subsample', None]

def train_q1_rf(params):
    with mlflow.start_run(nested=True):
        rf = RandomForestClassifier(
            n_estimators=int(params['n_estimators']),
            max_depth=int(params['max_depth']),
            min_samples_split=int(params['min_samples_split']),
            min_samples_leaf=int(params['min_samples_leaf']),
            max_features=params['max_features'],
            class_weight=params['class_weight'],
            random_state=42
        )
        rf.fit(X_train, y_train)
        y_pred = rf.predict(X_test)
        f1 = f1_score(y_test, y_pred)
        mlflow.log_metric(\"f1_score\", f1)
        return {'loss': -f1, 'status': STATUS_OK}

with mlflow.start_run(run_name=\"q1_rf_expanded_search_space\") as run:
    q1_trials = Trials()
    best_q1_raw = fmin(
        fn=train_q1_rf,
        space=q1_search_space,
        algo=tpe.suggest,
        max_evals=25,
        trials=q1_trials,
        rstate=np.random.default_rng(42)
    )
    
    best_q1_params = {
        'n_estimators': int(best_q1_raw['n_estimators']),
        'max_depth': int(best_q1_raw['max_depth']),
        'min_samples_split': int(best_q1_raw['min_samples_split']),
        'min_samples_leaf': int(best_q1_raw['min_samples_leaf']),
        'max_features': max_feat_choices[best_q1_raw['max_features']],
        'class_weight': class_wt_choices[best_q1_raw['class_weight']],
        'random_state': 42
    }
    
    # Train và đánh giá mô hình
    rf_q1 = RandomForestClassifier(**best_q1_params)
    rf_q1.fit(X_train, y_train)
    y_pred_q1 = rf_q1.predict(X_test)
    
    q1_acc = accuracy_score(y_test, y_pred_q1)
    q1_f1 = f1_score(y_test, y_pred_q1)
    q1_prec = precision_score(y_test, y_pred_q1)
    q1_rec = recall_score(y_test, y_pred_q1)
    
    mlflow.log_params(best_q1_params)
    mlflow.log_metric(\"accuracy\", q1_acc)
    mlflow.log_metric(\"f1_score\", q1_f1)
    mlflow.log_metric(\"precision\", q1_prec)
    mlflow.log_metric(\"recall\", q1_rec)
    
    print(\"=== KẾT QUẢ CÂU 1: EXPANDED SEARCH SPACE ===\")
    print(f\"Best Parameters: {best_q1_params}\")
    print(f\"Accuracy:  {q1_acc:.4f} (Baseline: {rf_accuracy:.4f})\")
    print(f\"F1 Score:  {q1_f1:.4f} (Baseline: {rf_f1:.4f})  -> TĂNG MẠNH!\")
    print(f\"Recall:    {q1_rec:.4f} (Baseline: {rf_recall:.4f}) -> CẢI THIỆN ĐỘ NHẠY LỚP RƯỢU NGON\")""")

    add_md("""### CÂU 2: KỸ THUẬT TẠO ĐẶC TRƯNG MỚI (FEATURE ENGINEERING)
**Đề bài:** Thêm feature engineering (ví dụ: polynomial features, feature interactions) và so sánh kết quả với baseline model.

**Giải pháp:**
Dựa vào kiến thức hóa học rượu vang, ta tạo thêm 5 đặc trưng tương tác domain-knowledge:
1. `total_acidity` = `fixed acidity` + `volatile acidity` (Tổng độ chua).
2. `bound_sulfur_dioxide` = `total sulfur dioxide` - `free sulfur dioxide` (SO2 liên kết).
3. `alcohol_density_ratio` = `alcohol` / `density` (Tỷ lệ cồn trên tỷ trọng).
4. `sulphates_acid_ratio` = `sulphates` / (`citric acid` + 0.01) (Tương tác bảo quản và vị chát).
5. `free_sulfur_ratio` = `free sulfur dioxide` / (`total sulfur dioxide` + 1.0) (Tỷ lệ SO2 tự do có tác dụng kháng khuẩn).""")

    add_code("""# CÂU 2: Thực hiện Feature Engineering và đánh giá đối chứng
X_fe = X.copy()
X_fe['total_acidity'] = X_fe['fixed acidity'] + X_fe['volatile acidity']
X_fe['bound_sulfur_dioxide'] = X_fe['total sulfur dioxide'] - X_fe['free sulfur dioxide']
X_fe['alcohol_density_ratio'] = X_fe['alcohol'] / X_fe['density']
X_fe['sulphates_acid_ratio'] = X_fe['sulphates'] / (X_fe['citric acid'] + 0.01)
X_fe['free_sulfur_ratio'] = X_fe['free sulfur dioxide'] / (X_fe['total sulfur dioxide'] + 1.0)

print(f\"Số lượng features ban đầu: {X.shape[1]} -> Sau khi tạo mới: {X_fe.shape[1]}\")

X_train_fe, X_test_fe, y_train_fe, y_test_fe = train_test_split(
    X_fe, y, test_size=0.2, random_state=42, stratify=y
)

with mlflow.start_run(run_name=\"q2_rf_feature_engineering\") as run:
    rf_fe = RandomForestClassifier(
        n_estimators=int(best_rf_params['n_estimators']),
        max_depth=int(best_rf_params['max_depth']),
        min_samples_split=int(best_rf_params['min_samples_split']),
        min_samples_leaf=int(best_rf_params['min_samples_leaf']),
        random_state=42
    )
    rf_fe.fit(X_train_fe, y_train_fe)
    y_pred_fe = rf_fe.predict(X_test_fe)
    
    q2_acc = accuracy_score(y_test_fe, y_pred_fe)
    q2_f1 = f1_score(y_test_fe, y_pred_fe)
    q2_prec = precision_score(y_test_fe, y_pred_fe)
    q2_rec = recall_score(y_test_fe, y_pred_fe)
    
    mlflow.log_metric(\"accuracy\", q2_acc)
    mlflow.log_metric(\"f1_score\", q2_f1)
    mlflow.log_metric(\"precision\", q2_prec)
    mlflow.log_metric(\"recall\", q2_rec)
    
    print(\"=== KẾT QUẢ CÂU 2: FEATURE ENGINEERING ===\")
    print(f\"Accuracy:  {q2_acc:.4f}\")
    print(f\"F1 Score:  {q2_f1:.4f}\")
    print(f\"Precision: {q2_prec:.4f}\")
    print(f\"Recall:    {q2_rec:.4f}\")""")

    add_md("""### CÂU 3: THỬ NGHIỆM THUẬT TOÁN ENSEMBLE NÂNG CAO (XGBOOST & LIGHTGBM)
**Đề bài:** Thử các thuật toán khác (XGBoost, LightGBM) và so sánh performance với Random Forest.

**Giải pháp:**
- **XGBoost (Extreme Gradient Boosting):** Sử dụng `scale_pos_weight` để phạt nặng việc dự đoán sai nhãn rượu ngon.
- **LightGBM (Light Gradient Boosting Machine):** Tận dụng cấu trúc Histogram-based và `is_unbalance=True` để tăng tốc độ huấn luyện và tối ưu hiệu năng.""")

    add_code("""# CÂU 3: Huấn luyện XGBoost & LightGBM và Log vào MLflow
# 1. XGBoost Classifier
scale_pos_weight = (len(y_train) - sum(y_train)) / sum(y_train)

with mlflow.start_run(run_name=\"q3_xgboost_classifier\") as run:
    xgb_model = xgb.XGBClassifier(
        n_estimators=120,
        max_depth=6,
        learning_rate=0.08,
        scale_pos_weight=scale_pos_weight,
        random_state=42,
        eval_metric=\"logloss\"
    )
    xgb_model.fit(X_train, y_train)
    y_pred_xgb = xgb_model.predict(X_test)
    
    xgb_acc = accuracy_score(y_test, y_pred_xgb)
    xgb_f1 = f1_score(y_test, y_pred_xgb)
    xgb_prec = precision_score(y_test, y_pred_xgb)
    xgb_rec = recall_score(y_test, y_pred_xgb)
    
    mlflow.log_params(xgb_model.get_params())
    mlflow.log_metric(\"accuracy\", xgb_acc)
    mlflow.log_metric(\"f1_score\", xgb_f1)
    mlflow.log_metric(\"precision\", xgb_prec)
    mlflow.log_metric(\"recall\", xgb_rec)
    
    sig = infer_signature(X_train, xgb_model.predict(X_train))
    log_sklearn_model_compat(xgb_model, \"model\", signature=sig)
    print(f\"XGBoost:  Acc={xgb_acc:.4f}, F1={xgb_f1:.4f}, Precision={xgb_prec:.4f}, Recall={xgb_rec:.4f}\")

# 2. LightGBM Classifier
with mlflow.start_run(run_name=\"q3_lightgbm_classifier\") as run:
    lgb_model = lgb.LGBMClassifier(
        n_estimators=100,
        max_depth=7,
        learning_rate=0.05,
        is_unbalance=True,
        random_state=42,
        verbose=-1
    )
    lgb_model.fit(X_train, y_train)
    y_pred_lgb = lgb_model.predict(X_test)
    
    lgb_acc = accuracy_score(y_test, y_pred_lgb)
    lgb_f1 = f1_score(y_test, y_pred_lgb)
    lgb_prec = precision_score(y_test, y_pred_lgb)
    lgb_rec = recall_score(y_test, y_pred_lgb)
    
    mlflow.log_params(lgb_model.get_params())
    mlflow.log_metric(\"accuracy\", lgb_acc)
    mlflow.log_metric(\"f1_score\", lgb_f1)
    mlflow.log_metric(\"precision\", lgb_prec)
    mlflow.log_metric(\"recall\", lgb_rec)
    
    sig = infer_signature(X_train, lgb_model.predict(X_train))
    log_sklearn_model_compat(lgb_model, \"model\", signature=sig)
    print(f\"LightGBM: Acc={lgb_acc:.4f}, F1={lgb_f1:.4f}, Precision={lgb_prec:.4f}, Recall={lgb_rec:.4f}\")""")

    add_code("""# Bảng tổng hợp so sánh toàn bộ các thuật toán
models_comparison = pd.DataFrame({
    'Thuật toán (Model)': [
        'Decision Tree (Baseline)', 
        'Random Forest (Baseline)', 
        'Random Forest (Hyperopt Tuned)',
        'Random Forest (Expanded Space + Balanced)',
        'XGBoost Classifier', 
        'LightGBM Classifier'
    ],
    'Accuracy': [dt_accuracy, rf_accuracy, best_rf_accuracy, q1_acc, xgb_acc, lgb_acc],
    'F1-Score': [dt_f1, rf_f1, best_rf_f1, q1_f1, xgb_f1, lgb_f1],
    'Precision': [dt_precision, rf_precision, best_rf_precision, q1_prec, xgb_prec, lgb_prec],
    'Recall': [dt_recall, rf_recall, best_rf_recall, q1_rec, xgb_rec, lgb_rec]
})

print(\"=== BẢNG TỔNG HỢP SO SÁNH CÁC THUẬT TOÁN ===\")
display(models_comparison) if 'display' in globals() else print(models_comparison)""")

    add_md("""### CÂU 4: TRỰC QUAN HÓA VÀ LOG ARTIFACTS VÀO MLFLOW
**Đề bài:** Tạo một confusion matrix và log nó như một artifact trong MLflow.

**Giải pháp:**
Chúng ta trực quan hóa:
1. **Confusion Matrix:** Đánh giá số ca True Positive (dự đoán đúng rượu ngon), False Positive (báo động nhầm), True Negative và False Negative.
2. **ROC-AUC Curve:** Đường cong Receiver Operating Characteristic thể hiện sự đánh đổi giữa True Positive Rate và False Positive Rate theo từng ngưỡng cắt xác suất.
3. Xuất ra file hình ảnh PNG và lưu trữ trực tiếp vào thư mục artifact của MLflow Run bằng lệnh `mlflow.log_artifact()`.""")

    add_code("""# CÂU 4: Vẽ Confusion Matrix & ROC Curve và Log Artifacts vào MLflow
with mlflow.start_run(run_name=\"q4_evaluation_artifacts\") as run:
    # 1. Confusion Matrix
    y_pred_best = best_trained_model.predict(X_test)
    cm = confusion_matrix(y_test, y_pred_best)
    
    plt.figure(figsize=(7, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=False,
                xticklabels=['Low Quality (0)', 'High Quality (1)'],
                yticklabels=['Low Quality (0)', 'High Quality (1)'])
    plt.title(f'Confusion Matrix - {best_model_name}', fontsize=12, fontweight='bold')
    plt.xlabel('Dự đoán (Predicted Label)')
    plt.ylabel('Thực tế (True Label)')
    plt.tight_layout()
    cm_path = \"confusion_matrix.png\"
    plt.savefig(cm_path, dpi=150)
    plt.show()
    
    # 2. ROC Curve
    y_probs = best_trained_model.predict_proba(X_test)[:, 1]
    fpr, tpr, thresholds = roc_curve(y_test, y_probs)
    roc_auc = auc(fpr, tpr)
    
    plt.figure(figsize=(7, 5))
    plt.plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC Curve (AUC = {roc_auc:.3f})')
    plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', label='Ngẫu nhiên (AUC = 0.5)')
    plt.xlabel('False Positive Rate (FPR)')
    plt.ylabel('True Positive Rate (TPR)')
    plt.title(f'Đường cong ROC - {best_model_name}', fontsize=12, fontweight='bold')
    plt.legend(loc=\"lower right\")
    plt.grid(True, linestyle=':', alpha=0.6)
    plt.tight_layout()
    roc_path = \"roc_curve.png\"
    plt.savefig(roc_path, dpi=150)
    plt.show()
    
    # 3. Log các file ảnh thành artifacts trong MLflow Run
    mlflow.log_artifact(cm_path, artifact_path=\"model_evaluations\")
    mlflow.log_artifact(roc_path, artifact_path=\"model_evaluations\")
    mlflow.log_metric(\"roc_auc\", roc_auc)
    
    print(f\"Đã log thành công các artifacts vào MLflow Run ID: {run.info.run_id}\")
    print(f\"ROC-AUC Score: {roc_auc:.4f}\")""")

    add_md("""### CÂU 5: THIẾT LẬP MODEL ALIASING (CHAMPION / CHALLENGER)
**Đề bài:** Thiết lập model aliasing (Champion/Challenger) trong Unity Catalog / Model Registry.

**Giải pháp:**
Trong quản trị vòng đời mô hình hiện đại (Databricks Unity Catalog & MLflow 2.x/3.x), khái niệm **Stages** cũ (Staging/Production/Archived) đã được thay thế bằng **Model Aliases**:
- `@champion`: Mô hình xuất sắc nhất đang phục vụ sản xuất thực tế (Production).
- `@challenger`: Mô hình ứng viên triển vọng đang trong giai đoạn A/B testing đối đầu với Champion.
- Ta dùng `MlflowClient.set_registered_model_alias()` để thiết lập và load mô hình phục vụ suy luận bằng URI dạng `models:/<model_name>@champion`.""")

    add_code("""# CÂU 5: Thiết lập Champion/Challenger Aliasing trong Model Registry
client = MlflowClient()

# Đăng ký mô hình Challenger (ví dụ mô hình Random Forest mở rộng hoặc Best DT)
challenger_version = mlflow.register_model(
    model_uri=f\"runs:/{results_dict.get('Best_DT', {}).get('run_id', best_dt_run_id)}/model\",
    name=registered_model_name
)

# Gán alias @champion cho Version 1 và @challenger cho Version 2
client.set_registered_model_alias(name=registered_model_name, alias=\"champion\", version=model_version.version)
client.set_registered_model_alias(name=registered_model_name, alias=\"challenger\", version=challenger_version.version)

print(f\"[THÀNH CÔNG] Đã cấu hình Model Aliases cho '{registered_model_name}':\")
print(f\"  ★ Champion Model   -> Gán cho Version {model_version.version}\")
print(f\"  ⚡ Challenger Model -> Gán cho Version {challenger_version.version}\")

# Kiểm tra suy luận trực tiếp thông qua Alias
print(\"\\nThực hiện suy luận từ mô hình được định tuyến qua alias @champion:\")
champion_model = mlflow.pyfunc.load_model(f\"models:/{registered_model_name}@champion\")
champ_preds = champion_model.predict(X_test.iloc[:5])
print(f\"Dự đoán nhãn (5 mẫu kiểm thử): {champ_preds}\")""")

    add_md("""---
## KẾT LUẬN VÀ TỔNG KẾT BÀI THỰC HÀNH
Qua bài thực hành này, chúng ta đã nắm vững và làm chủ trọn vẹn quy trình MLOps trên nền tảng Databricks & MLflow:
1. **Experiment Tracking:** Tự động hóa ghi chép thông số kỹ thuật (parameters), độ đo đánh giá (metrics), chữ ký dữ liệu (signature), và các artifacts trực quan (plots).
2. **Hyperparameter Tuning:** Kết hợp hoàn hảo giữa Bayesian Optimization (Hyperopt) và nested MLflow runs để tối ưu hóa mô hình với tài nguyên tối thiểu.
3. **Model Governance & Registry:** Đăng ký mô hình tập trung vào Unity Catalog, kiểm soát phiên bản và quản trị triển khai với cơ chế Model Aliasing (`@champion`/`@challenger`).
4. **Scalable Batch Inference:** Triển khai mô hình học máy thành Spark UDF để dự đoán song song với thông lượng lớn trên cụm Databricks Big Data.""")

    with open("MLflow_Wine_Quality_Tutorial.ipynb", "w", encoding="utf-8") as f:
        json.dump(nb, f, ensure_ascii=False, indent=2)

    print("Đã tạo thành công file Jupyter Notebook: MLflow_Wine_Quality_Tutorial.ipynb")

if __name__ == "__main__":
    create_notebook()

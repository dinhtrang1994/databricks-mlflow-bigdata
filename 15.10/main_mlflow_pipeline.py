#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
=============================================================================
BÀI THỰC HÀNH: MLFLOW TÍCH HỢP TRÊN DATABRICKS
Pipeline Huấn Luyện, Tracking, Tuning Siêu Tham Số, Đăng Ký Mô Hình & Suy Luận
=============================================================================
"""

import os
import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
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


def setup_environment():
    """Khởi tạo môi trường MLflow và thư mục artifacts."""
    os.makedirs("artifacts_output", exist_ok=True)
    
    is_databricks = "DATABRICKS_RUNTIME_VERSION" in os.environ
    if is_databricks:
        try:
            from pyspark.sql import SparkSession
            spark = SparkSession.builder.getOrCreate()
            user = spark.sql("SELECT current_user()").first()[0]
            exp_path = f"/Users/{user}/wine-quality-experiment"
        except Exception:
            exp_path = "/Shared/wine-quality-experiment"
        mlflow.set_experiment(exp_path)
        print(f"[Môi trường Databricks] Experiment: {exp_path}")
    else:
        mlflow.set_tracking_uri("sqlite:///mlflow.db")
        mlflow.set_experiment("wine-quality-experiment")
        print(f"[Môi trường Local/Server] Tracking URI: {mlflow.get_tracking_uri()}")

    client = MlflowClient()
    return is_databricks, client


def load_and_preprocess_data():
    """Tải và tiền xử lý dữ liệu Wine Quality."""
    data_file = "winequality-red.csv"
    if not os.path.exists(data_file):
        url = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv"
        print(f"Đang tải dữ liệu từ UCI: {url}")
        df = pd.read_csv(url, sep=';')
        df.to_csv(data_file, sep=';', index=False)
    else:
        df = pd.read_csv(data_file, sep=';')

    # Binary classification: quality >= 7 là 1, ngược lại 0
    df['high_quality'] = (df['quality'] >= 7).astype(int)
    
    # Correlation Heatmap
    plt.figure(figsize=(10, 8))
    sns.heatmap(df.corr(), annot=False, cmap='coolwarm')
    plt.title('Feature Correlation Matrix - Red Wine Quality')
    plt.tight_layout()
    plt.savefig("artifacts_output/correlation_matrix.png", dpi=150)
    plt.close()
    
    X = df.drop(['quality', 'high_quality'], axis=1)
    y = df['high_quality']
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    return df, X, y, X_train, X_test, y_train, y_test


def log_model_compat(model, name="model", signature=None, input_example=None):
    """Ghi model vào MLflow hỗ trợ an toàn mọi phiên bản."""
    try:
        return mlflow.sklearn.log_model(
            model,
            name=name,
            signature=signature,
            input_example=input_example,
            serialization_format="cloudpickle"
        )
    except Exception:
        return mlflow.sklearn.log_model(
            model,
            name,
            signature=signature,
            input_example=input_example
        )


def main():
    print("="*70)
    print(" KHỞI ĐỘNG MLFLOW PIPELINE: RED WINE QUALITY CLASSIFICATION")
    print("="*70)
    
    is_databricks, client = setup_environment()
    df, X, y, X_train, X_test, y_train, y_test = load_and_preprocess_data()
    print(f"Kích thước tập dữ liệu: {df.shape}")
    print(f"Tập huấn luyện: {X_train.shape}, Tập kiểm thử: {X_test.shape}")
    
    results = {}
    
    # -------------------------------------------------------------
    # 1. Decision Tree Baseline
    # -------------------------------------------------------------
    print("\n[1/7] Huấn luyện Decision Tree Baseline...")
    with mlflow.start_run(run_name="decision_tree_baseline") as run:
        dt = DecisionTreeClassifier(max_depth=10, min_samples_split=5, random_state=42)
        dt.fit(X_train, y_train)
        y_pred = dt.predict(X_test)
        
        acc = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred)
        rec = recall_score(y_test, y_pred)
        
        mlflow.log_params({"max_depth": 10, "min_samples_split": 5, "model_type": "DecisionTree"})
        mlflow.log_metrics({"accuracy": acc, "f1_score": f1, "precision": prec, "recall": rec})
        
        sig = infer_signature(X_train, dt.predict(X_train))
        log_model_compat(dt, "model", signature=sig, input_example=X_train.iloc[:5])
        
        results['DT_Baseline'] = {'Acc': acc, 'F1': f1, 'Precision': prec, 'Recall': rec, 'run_id': run.info.run_id}
        print(f"   Accuracy: {acc:.4f} | F1: {f1:.4f} | Precision: {prec:.4f} | Recall: {rec:.4f}")

    # -------------------------------------------------------------
    # 2. Random Forest Baseline
    # -------------------------------------------------------------
    print("\n[2/7] Huấn luyện Random Forest Baseline...")
    with mlflow.start_run(run_name="random_forest_baseline") as run:
        rf = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
        rf.fit(X_train, y_train)
        y_pred = rf.predict(X_test)
        
        acc = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred)
        rec = recall_score(y_test, y_pred)
        
        mlflow.log_params({"n_estimators": 100, "max_depth": 10, "model_type": "RandomForest"})
        mlflow.log_metrics({"accuracy": acc, "f1_score": f1, "precision": prec, "recall": rec})
        
        sig = infer_signature(X_train, rf.predict(X_train))
        log_model_compat(rf, "model", signature=sig, input_example=X_train.iloc[:5])
        
        results['RF_Baseline'] = {'Acc': acc, 'F1': f1, 'Precision': prec, 'Recall': rec, 'run_id': run.info.run_id}
        print(f"   Accuracy: {acc:.4f} | F1: {f1:.4f} | Precision: {prec:.4f} | Recall: {rec:.4f}")

    # -------------------------------------------------------------
    # 3. Hyperopt Tuning cho DT & RF
    # -------------------------------------------------------------
    print("\n[3/7] Tối ưu hóa siêu tham số bằng Hyperopt (Bayesian TPE)...")
    
    # Tuning DT
    dt_space = {
        'max_depth': scope.int(hp.quniform('max_depth', 5, 20, 1)),
        'min_samples_split': scope.int(hp.quniform('min_samples_split', 2, 20, 1)),
        'min_samples_leaf': scope.int(hp.quniform('min_samples_leaf', 1, 10, 1)),
        'criterion': hp.choice('criterion', ['gini', 'entropy'])
    }
    def dt_obj(params):
        with mlflow.start_run(nested=True):
            clf = DecisionTreeClassifier(
                max_depth=int(params['max_depth']),
                min_samples_split=int(params['min_samples_split']),
                min_samples_leaf=int(params['min_samples_leaf']),
                criterion=params['criterion'],
                random_state=42
            )
            clf.fit(X_train, y_train)
            score = f1_score(y_test, clf.predict(X_test))
            mlflow.log_metric("f1_score", score)
            return {'loss': -score, 'status': STATUS_OK}

    with mlflow.start_run(run_name="dt_hyperopt_tuning"):
        best_dt_raw = fmin(fn=dt_obj, space=dt_space, algo=tpe.suggest, max_evals=15, rstate=np.random.default_rng(42))
        criterion_opts = ['gini', 'entropy']
        best_dt_raw['criterion'] = criterion_opts[best_dt_raw['criterion']]

    # Tuning RF
    rf_space = {
        'n_estimators': scope.int(hp.quniform('n_estimators', 50, 200, 10)),
        'max_depth': scope.int(hp.quniform('max_depth', 5, 20, 1)),
        'min_samples_split': scope.int(hp.quniform('min_samples_split', 2, 10, 1)),
        'min_samples_leaf': scope.int(hp.quniform('min_samples_leaf', 1, 5, 1))
    }
    def rf_obj(params):
        with mlflow.start_run(nested=True):
            clf = RandomForestClassifier(
                n_estimators=int(params['n_estimators']),
                max_depth=int(params['max_depth']),
                min_samples_split=int(params['min_samples_split']),
                min_samples_leaf=int(params['min_samples_leaf']),
                random_state=42
            )
            clf.fit(X_train, y_train)
            score = f1_score(y_test, clf.predict(X_test))
            mlflow.log_metric("f1_score", score)
            return {'loss': -score, 'status': STATUS_OK}

    with mlflow.start_run(run_name="rf_hyperopt_tuning"):
        best_rf_raw = fmin(fn=rf_obj, space=rf_space, algo=tpe.suggest, max_evals=20, rstate=np.random.default_rng(42))

    # Train Best DT & Best RF
    with mlflow.start_run(run_name="best_decision_tree") as run:
        b_dt = DecisionTreeClassifier(
            max_depth=int(best_dt_raw['max_depth']),
            min_samples_split=int(best_dt_raw['min_samples_split']),
            min_samples_leaf=int(best_dt_raw['min_samples_leaf']),
            criterion=best_dt_raw['criterion'],
            random_state=42
        )
        b_dt.fit(X_train, y_train)
        y_pred = b_dt.predict(X_test)
        b_dt_acc, b_dt_f1, b_dt_prec, b_dt_rec = accuracy_score(y_test, y_pred), f1_score(y_test, y_pred), precision_score(y_test, y_pred), recall_score(y_test, y_pred)
        mlflow.log_metrics({"accuracy": b_dt_acc, "f1_score": b_dt_f1, "precision": b_dt_prec, "recall": b_dt_rec})
        sig = infer_signature(X_train, b_dt.predict(X_train))
        log_model_compat(b_dt, "model", signature=sig)
        results['Best_DT'] = {'Acc': b_dt_acc, 'F1': b_dt_f1, 'Precision': b_dt_prec, 'Recall': b_dt_rec, 'run_id': run.info.run_id}

    with mlflow.start_run(run_name="best_random_forest") as run:
        b_rf = RandomForestClassifier(
            n_estimators=int(best_rf_raw['n_estimators']),
            max_depth=int(best_rf_raw['max_depth']),
            min_samples_split=int(best_rf_raw['min_samples_split']),
            min_samples_leaf=int(best_rf_raw['min_samples_leaf']),
            random_state=42
        )
        b_rf.fit(X_train, y_train)
        y_pred = b_rf.predict(X_test)
        b_rf_acc, b_rf_f1, b_rf_prec, b_rf_rec = accuracy_score(y_test, y_pred), f1_score(y_test, y_pred), precision_score(y_test, y_pred), recall_score(y_test, y_pred)
        mlflow.log_metrics({"accuracy": b_rf_acc, "f1_score": b_rf_f1, "precision": b_rf_prec, "recall": b_rf_rec})
        sig = infer_signature(X_train, b_rf.predict(X_train))
        log_model_compat(b_rf, "model", signature=sig)
        results['Best_RF'] = {'Acc': b_rf_acc, 'F1': b_rf_f1, 'Precision': b_rf_prec, 'Recall': b_rf_rec, 'run_id': run.info.run_id}

    print(f"   Best DT: F1 = {b_dt_f1:.4f} | Best RF: F1 = {b_rf_f1:.4f}")

    # -------------------------------------------------------------
    # 4. Đăng ký Best Model vào Model Registry
    # -------------------------------------------------------------
    reg_name = "main.default.wine_quality_classifier" if is_databricks else "wine_quality_classifier"
    best_overall_id = results['Best_DT']['run_id'] if b_dt_f1 > b_rf_f1 else results['Best_RF']['run_id']
    
    print(f"\n[4/7] Đăng ký model vào Registry với tên '{reg_name}'...")
    try:
        model_ver = mlflow.register_model(f"runs:/{best_overall_id}/model", name=reg_name)
    except Exception:
        reg_name = "wine_quality_classifier"
        model_ver = mlflow.register_model(f"runs:/{best_overall_id}/model", name=reg_name)
    print(f"   Model registered successfully! Version: {model_ver.version}")

    # -------------------------------------------------------------
    # 5. Lời giải 5 Câu hỏi thực hành mở rộng
    # -------------------------------------------------------------
    print("\n[5/7] Thực thi 5 Câu hỏi thực hành mở rộng...")
    
    # Câu 1: Expanded Space + Balanced Weights
    q1_space = {
        'n_estimators': scope.int(hp.quniform('n_estimators', 50, 300, 20)),
        'max_depth': scope.int(hp.quniform('max_depth', 5, 30, 2)),
        'min_samples_split': scope.int(hp.quniform('min_samples_split', 2, 12, 1)),
        'min_samples_leaf': scope.int(hp.quniform('min_samples_leaf', 1, 6, 1)),
        'max_features': hp.choice('max_features', ['sqrt', 'log2', None]),
        'class_weight': hp.choice('class_weight', ['balanced', 'balanced_subsample', None])
    }
    feat_opts = ['sqrt', 'log2', None]
    wt_opts = ['balanced', 'balanced_subsample', None]
    
    def q1_obj(p):
        with mlflow.start_run(nested=True):
            clf = RandomForestClassifier(
                n_estimators=int(p['n_estimators']),
                max_depth=int(p['max_depth']),
                min_samples_split=int(p['min_samples_split']),
                min_samples_leaf=int(p['min_samples_leaf']),
                max_features=p['max_features'],
                class_weight=p['class_weight'],
                random_state=42
            )
            clf.fit(X_train, y_train)
            score = f1_score(y_test, clf.predict(X_test))
            mlflow.log_metric("f1_score", score)
            return {'loss': -score, 'status': STATUS_OK}

    with mlflow.start_run(run_name="q1_rf_expanded_search_space"):
        raw_q1 = fmin(fn=q1_obj, space=q1_space, algo=tpe.suggest, max_evals=25, rstate=np.random.default_rng(42))
        q1_rf = RandomForestClassifier(
            n_estimators=int(raw_q1['n_estimators']),
            max_depth=int(raw_q1['max_depth']),
            min_samples_split=int(raw_q1['min_samples_split']),
            min_samples_leaf=int(raw_q1['min_samples_leaf']),
            max_features=feat_opts[raw_q1['max_features']],
            class_weight=wt_opts[raw_q1['class_weight']],
            random_state=42
        )
        q1_rf.fit(X_train, y_train)
        y_pred = q1_rf.predict(X_test)
        results['Q1_RF_Expanded'] = {
            'Acc': accuracy_score(y_test, y_pred),
            'F1': f1_score(y_test, y_pred),
            'Precision': precision_score(y_test, y_pred),
            'Recall': recall_score(y_test, y_pred)
        }
        print(f"   [Câu 1] RF Expanded: F1 = {results['Q1_RF_Expanded']['F1']:.4f} (Recall = {results['Q1_RF_Expanded']['Recall']:.4f})")

    # Câu 2: Feature Engineering
    X_fe = X.copy()
    X_fe['total_acidity'] = X_fe['fixed acidity'] + X_fe['volatile acidity']
    X_fe['bound_sulfur_dioxide'] = X_fe['total sulfur dioxide'] - X_fe['free sulfur dioxide']
    X_fe['alcohol_density_ratio'] = X_fe['alcohol'] / X_fe['density']
    X_fe['sulphates_acid_ratio'] = X_fe['sulphates'] / (X_fe['citric acid'] + 0.01)
    X_fe['free_sulfur_ratio'] = X_fe['free sulfur dioxide'] / (X_fe['total sulfur dioxide'] + 1.0)
    X_train_fe, X_test_fe, y_train_fe, y_test_fe = train_test_split(X_fe, y, test_size=0.2, random_state=42, stratify=y)
    
    rf_fe = RandomForestClassifier(n_estimators=int(best_rf_raw['n_estimators']), max_depth=int(best_rf_raw['max_depth']), random_state=42)
    rf_fe.fit(X_train_fe, y_train_fe)
    y_pred_fe = rf_fe.predict(X_test_fe)
    results['Q2_RF_Feature_Eng'] = {
        'Acc': accuracy_score(y_test_fe, y_pred_fe),
        'F1': f1_score(y_test_fe, y_pred_fe),
        'Precision': precision_score(y_test_fe, y_pred_fe),
        'Recall': recall_score(y_test_fe, y_pred_fe)
    }
    print(f"   [Câu 2] Feature Engineering RF: F1 = {results['Q2_RF_Feature_Eng']['F1']:.4f}")

    # Câu 3: XGBoost & LightGBM
    scale_pos = (len(y_train) - sum(y_train)) / sum(y_train)
    m_xgb = xgb.XGBClassifier(n_estimators=120, max_depth=6, learning_rate=0.08, scale_pos_weight=scale_pos, random_state=42, eval_metric="logloss")
    m_xgb.fit(X_train, y_train)
    y_pred_xgb = m_xgb.predict(X_test)
    results['Q3_XGBoost'] = {
        'Acc': accuracy_score(y_test, y_pred_xgb),
        'F1': f1_score(y_test, y_pred_xgb),
        'Precision': precision_score(y_test, y_pred_xgb),
        'Recall': recall_score(y_test, y_pred_xgb)
    }

    m_lgb = lgb.LGBMClassifier(n_estimators=100, max_depth=7, learning_rate=0.05, is_unbalance=True, random_state=42, verbose=-1)
    m_lgb.fit(X_train, y_train)
    y_pred_lgb = m_lgb.predict(X_test)
    results['Q3_LightGBM'] = {
        'Acc': accuracy_score(y_test, y_pred_lgb),
        'F1': f1_score(y_test, y_pred_lgb),
        'Precision': precision_score(y_test, y_pred_lgb),
        'Recall': recall_score(y_test, y_pred_lgb)
    }
    print(f"   [Câu 3] XGBoost: F1 = {results['Q3_XGBoost']['F1']:.4f} | LightGBM: F1 = {results['Q3_LightGBM']['F1']:.4f}")

    # Câu 4: Artifacts (Confusion Matrix & ROC Curve)
    with mlflow.start_run(run_name="q4_evaluation_artifacts") as run:
        cm = confusion_matrix(y_test, y_pred_xgb)
        plt.figure(figsize=(6, 5))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=False,
                    xticklabels=['Low Quality (0)', 'High Quality (1)'],
                    yticklabels=['Low Quality (0)', 'High Quality (1)'])
        plt.title('Confusion Matrix - Best Classifier')
        plt.xlabel('Predicted')
        plt.ylabel('Actual')
        plt.tight_layout()
        cm_file = "artifacts_output/confusion_matrix.png"
        plt.savefig(cm_file, dpi=150)
        plt.close()

        y_probs = m_xgb.predict_proba(X_test)[:, 1]
        fpr, tpr, _ = roc_curve(y_test, y_probs)
        roc_auc_val = auc(fpr, tpr)
        plt.figure(figsize=(6, 5))
        plt.plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC curve (AUC = {roc_auc_val:.3f})')
        plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
        plt.xlabel('False Positive Rate')
        plt.ylabel('True Positive Rate')
        plt.title('ROC Curve')
        plt.legend(loc="lower right")
        plt.tight_layout()
        roc_file = "artifacts_output/roc_curve.png"
        plt.savefig(roc_file, dpi=150)
        plt.close()

        mlflow.log_artifact(cm_file, artifact_path="evaluation_charts")
        mlflow.log_artifact(roc_file, artifact_path="evaluation_charts")
        mlflow.log_metric("roc_auc", roc_auc_val)
        print(f"   [Câu 4] Đã lưu và log artifacts: confusion_matrix.png, roc_curve.png (AUC = {roc_auc_val:.4f})")

    # Câu 5: Model Aliasing Champion/Challenger
    challenger_ver = mlflow.register_model(f"runs:/{results['Best_DT']['run_id']}/model", name=reg_name)
    client.set_registered_model_alias(name=reg_name, alias="champion", version=model_ver.version)
    client.set_registered_model_alias(name=reg_name, alias="challenger", version=challenger_ver.version)
    print(f"   [Câu 5] Đã gán alias @champion cho Version {model_ver.version} và @challenger cho Version {challenger_ver.version}")

    # Summary Table
    df_res = pd.DataFrame(results).T
    print("\n" + "="*70)
    print(" BẢNG TỔNG KẾT TOÀN BỘ KẾT QUẢ THỰC NGHIỆM")
    print("="*70)
    print(df_res[['Acc', 'F1', 'Precision', 'Recall']])
    df_res.to_csv("artifacts_output/final_experiment_results.csv")
    print("\n[Hoàn tất] Dữ liệu tổng kết đã được lưu vào 'artifacts_output/final_experiment_results.csv'")


if __name__ == '__main__':
    main()

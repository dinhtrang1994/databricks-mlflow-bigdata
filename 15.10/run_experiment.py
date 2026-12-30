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

# 1. Setup MLflow
mlflow.set_tracking_uri("sqlite:///mlflow.db")
experiment_name = "wine-quality-experiment"
mlflow.set_experiment(experiment_name)
client = MlflowClient()

print(f"Tracking URI: {mlflow.get_tracking_uri()}")
print(f"Experiment: {experiment_name}")

# 2. Load and Prepare Data
data_path = "winequality-red.csv"
if not os.path.exists(data_path):
    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv"
    wine_df = pd.read_csv(url, sep=';')
    wine_df.to_csv(data_path, sep=';', index=False)
else:
    wine_df = pd.read_csv(data_path, sep=';')

wine_df['high_quality'] = (wine_df['quality'] >= 7).astype(int)
print(f"Dataset shape: {wine_df.shape}")
print(f"Class distribution:\n{wine_df['high_quality'].value_counts()}")

# Correlation heatmap
os.makedirs("artifacts_output", exist_ok=True)
plt.figure(figsize=(10, 8))
sns.heatmap(wine_df.corr(), annot=False, cmap='coolwarm')
plt.title('Feature Correlation Matrix')
plt.tight_layout()
plt.savefig("artifacts_output/correlation_matrix.png", dpi=150)
plt.close()

def log_sklearn_safe(model, name="model", signature=None, input_example=None):
    try:
        return mlflow.sklearn.log_model(
            model,
            name=name,
            signature=signature,
            input_example=input_example,
            serialization_format="cloudpickle"
        )
    except TypeError:
        return mlflow.sklearn.log_model(
            model,
            name,
            signature=signature,
            input_example=input_example
        )

# Split
X = wine_df.drop(['quality', 'high_quality'], axis=1)
y = wine_df['high_quality']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"X_train: {X_train.shape}, X_test: {X_test.shape}")

results_dict = {}

# 3. Decision Tree Baseline
with mlflow.start_run(run_name="decision_tree_baseline") as run:
    max_depth = 10
    min_samples_split = 5
    mlflow.log_param("max_depth", max_depth)
    mlflow.log_param("min_samples_split", min_samples_split)
    mlflow.log_param("model_type", "DecisionTree")
    
    dt_model = DecisionTreeClassifier(
        max_depth=max_depth,
        min_samples_split=min_samples_split,
        random_state=42
    )
    dt_model.fit(X_train, y_train)
    y_pred = dt_model.predict(X_test)
    
    dt_acc = accuracy_score(y_test, y_pred)
    dt_f1 = f1_score(y_test, y_pred)
    dt_prec = precision_score(y_test, y_pred)
    dt_rec = recall_score(y_test, y_pred)
    
    mlflow.log_metric("accuracy", dt_acc)
    mlflow.log_metric("f1_score", dt_f1)
    mlflow.log_metric("precision", dt_prec)
    mlflow.log_metric("recall", dt_rec)
    
    sig = infer_signature(X_train, dt_model.predict(X_train))
    log_sklearn_safe(dt_model, "model", signature=sig, input_example=X_train.iloc[:5])
    
    dt_run_id = run.info.run_id
    results_dict['DT_Baseline'] = {'accuracy': dt_acc, 'f1': dt_f1, 'precision': dt_prec, 'recall': dt_rec, 'run_id': dt_run_id}
    print(f"DT Baseline: Acc={dt_acc:.4f}, F1={dt_f1:.4f}")

# 4. Random Forest Baseline
with mlflow.start_run(run_name="random_forest_baseline") as run:
    n_estimators = 100
    max_depth = 10
    mlflow.log_param("n_estimators", n_estimators)
    mlflow.log_param("max_depth", max_depth)
    mlflow.log_param("model_type", "RandomForest")
    
    rf_model = RandomForestClassifier(
        n_estimators=n_estimators,
        max_depth=max_depth,
        random_state=42
    )
    rf_model.fit(X_train, y_train)
    y_pred = rf_model.predict(X_test)
    
    rf_acc = accuracy_score(y_test, y_pred)
    rf_f1 = f1_score(y_test, y_pred)
    rf_prec = precision_score(y_test, y_pred)
    rf_rec = recall_score(y_test, y_pred)
    
    mlflow.log_metric("accuracy", rf_acc)
    mlflow.log_metric("f1_score", rf_f1)
    mlflow.log_metric("precision", rf_prec)
    mlflow.log_metric("recall", rf_rec)
    
    sig = infer_signature(X_train, rf_model.predict(X_train))
    log_sklearn_safe(rf_model, "model", signature=sig, input_example=X_train.iloc[:5])
    
    rf_run_id = run.info.run_id
    results_dict['RF_Baseline'] = {'accuracy': rf_acc, 'f1': rf_f1, 'precision': rf_prec, 'recall': rf_rec, 'run_id': rf_run_id}
    print(f"RF Baseline: Acc={rf_acc:.4f}, F1={rf_f1:.4f}")

# 5. Hyperopt Tuning for DT
dt_search_space = {
    'max_depth': scope.int(hp.quniform('max_depth', 5, 20, 1)),
    'min_samples_split': scope.int(hp.quniform('min_samples_split', 2, 20, 1)),
    'min_samples_leaf': scope.int(hp.quniform('min_samples_leaf', 1, 10, 1)),
    'criterion': hp.choice('criterion', ['gini', 'entropy'])
}

def train_dt_model(params):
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
        mlflow.log_metric("f1_score", f1)
        return {'loss': -f1, 'status': STATUS_OK}

with mlflow.start_run(run_name="dt_hyperopt_tuning"):
    dt_trials = Trials()
    best_dt_params = fmin(
        fn=train_dt_model,
        space=dt_search_space,
        algo=tpe.suggest,
        max_evals=15,
        trials=dt_trials,
        rstate=np.random.default_rng(42)
    )

criterion_choices = ['gini', 'entropy']
best_dt_params['criterion'] = criterion_choices[best_dt_params['criterion']]
print(f"Best DT params: {best_dt_params}")

# 6. Hyperopt Tuning for RF
rf_search_space = {
    'n_estimators': scope.int(hp.quniform('n_estimators', 50, 200, 10)),
    'max_depth': scope.int(hp.quniform('max_depth', 5, 20, 1)),
    'min_samples_split': scope.int(hp.quniform('min_samples_split', 2, 10, 1)),
    'min_samples_leaf': scope.int(hp.quniform('min_samples_leaf', 1, 5, 1))
}

def train_rf_model(params):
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
        mlflow.log_metric("f1_score", f1)
        return {'loss': -f1, 'status': STATUS_OK}

with mlflow.start_run(run_name="rf_hyperopt_tuning"):
    rf_trials = Trials()
    best_rf_params = fmin(
        fn=train_rf_model,
        space=rf_search_space,
        algo=tpe.suggest,
        max_evals=20,
        trials=rf_trials,
        rstate=np.random.default_rng(42)
    )
print(f"Best RF params: {best_rf_params}")

# 7. Train Best DT
with mlflow.start_run(run_name="best_decision_tree") as run:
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
    b_dt_acc = accuracy_score(y_test, y_pred_dt)
    b_dt_f1 = f1_score(y_test, y_pred_dt)
    b_dt_prec = precision_score(y_test, y_pred_dt)
    b_dt_rec = recall_score(y_test, y_pred_dt)
    
    mlflow.log_metric("accuracy", b_dt_acc)
    mlflow.log_metric("f1_score", b_dt_f1)
    mlflow.log_metric("precision", b_dt_prec)
    mlflow.log_metric("recall", b_dt_rec)
    
    sig = infer_signature(X_train, best_dt.predict(X_train))
    log_sklearn_safe(best_dt, "model", signature=sig)
    
    best_dt_run_id = run.info.run_id
    results_dict['Best_DT'] = {'accuracy': b_dt_acc, 'f1': b_dt_f1, 'precision': b_dt_prec, 'recall': b_dt_rec, 'run_id': best_dt_run_id}
    print(f"Best DT: Acc={b_dt_acc:.4f}, F1={b_dt_f1:.4f}")

# 8. Train Best RF
with mlflow.start_run(run_name="best_random_forest") as run:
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
    b_rf_acc = accuracy_score(y_test, y_pred_rf)
    b_rf_f1 = f1_score(y_test, y_pred_rf)
    b_rf_prec = precision_score(y_test, y_pred_rf)
    b_rf_rec = recall_score(y_test, y_pred_rf)
    
    mlflow.log_metric("accuracy", b_rf_acc)
    mlflow.log_metric("f1_score", b_rf_f1)
    mlflow.log_metric("precision", b_rf_prec)
    mlflow.log_metric("recall", b_rf_rec)
    
    sig = infer_signature(X_train, best_rf.predict(X_train))
    log_sklearn_safe(best_rf, "model", signature=sig)
    
    best_rf_run_id = run.info.run_id
    results_dict['Best_RF'] = {'accuracy': b_rf_acc, 'f1': b_rf_f1, 'precision': b_rf_prec, 'recall': b_rf_rec, 'run_id': best_rf_run_id}
    print(f"Best RF: Acc={b_rf_acc:.4f}, F1={b_rf_f1:.4f}")

# 9. Register Best Model
model_name = "wine_quality_classifier"
if b_dt_f1 > b_rf_f1:
    best_overall_run_id = best_dt_run_id
    best_overall_model_type = "DecisionTree"
    best_overall_model = best_dt
else:
    best_overall_run_id = best_rf_run_id
    best_overall_model_type = "RandomForest"
    best_overall_model = best_rf

model_version = mlflow.register_model(
    model_uri=f"runs:/{best_overall_run_id}/model",
    name=model_name
)
print(f"Registered model '{model_name}' version {model_version.version} from run {best_overall_run_id}")

# 10. Question 1: Expanded Search Space with Class Imbalance Weighting
print("\n--- Running Question 1: Expanded Hyperopt Space & Balanced Weights ---")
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
        mlflow.log_metric("f1_score", f1)
        return {'loss': -f1, 'status': STATUS_OK}

with mlflow.start_run(run_name="q1_rf_expanded_tuning") as run:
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
    rf_q1 = RandomForestClassifier(**best_q1_params)
    rf_q1.fit(X_train, y_train)
    y_pred_q1 = rf_q1.predict(X_test)
    q1_acc = accuracy_score(y_test, y_pred_q1)
    q1_f1 = f1_score(y_test, y_pred_q1)
    q1_prec = precision_score(y_test, y_pred_q1)
    q1_rec = recall_score(y_test, y_pred_q1)
    results_dict['Q1_RF_Expanded'] = {'accuracy': q1_acc, 'f1': q1_f1, 'precision': q1_prec, 'recall': q1_rec, 'run_id': run.info.run_id}
    print(f"Q1 Expanded RF: Acc={q1_acc:.4f}, F1={q1_f1:.4f}, Recall={q1_rec:.4f}")

# 11. Question 2: Feature Engineering
print("\n--- Running Question 2: Feature Engineering ---")
X_fe = X.copy()
X_fe['total_acidity'] = X_fe['fixed acidity'] + X_fe['volatile acidity']
X_fe['bound_sulfur_dioxide'] = X_fe['total sulfur dioxide'] - X_fe['free sulfur dioxide']
X_fe['alcohol_density_ratio'] = X_fe['alcohol'] / X_fe['density']
X_fe['sulphates_acid_ratio'] = X_fe['sulphates'] / (X_fe['citric acid'] + 0.01)
X_fe['free_sulfur_ratio'] = X_fe['free sulfur dioxide'] / (X_fe['total sulfur dioxide'] + 1.0)

X_train_fe, X_test_fe, y_train_fe, y_test_fe = train_test_split(
    X_fe, y, test_size=0.2, random_state=42, stratify=y
)

with mlflow.start_run(run_name="q2_rf_feature_engineering") as run:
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
    
    mlflow.log_metric("accuracy", q2_acc)
    mlflow.log_metric("f1_score", q2_f1)
    mlflow.log_metric("precision", q2_prec)
    mlflow.log_metric("recall", q2_rec)
    results_dict['Q2_RF_Engineered'] = {'accuracy': q2_acc, 'f1': q2_f1, 'precision': q2_prec, 'recall': q2_rec, 'run_id': run.info.run_id}
    print(f"Q2 Feature Eng RF: Acc={q2_acc:.4f}, F1={q2_f1:.4f}")

# 12. Question 3: XGBoost & LightGBM
print("\n--- Running Question 3: XGBoost & LightGBM ---")
with mlflow.start_run(run_name="q3_xgboost_model") as run:
    scale_pos = (len(y_train) - sum(y_train)) / sum(y_train)
    xgb_model = xgb.XGBClassifier(
        n_estimators=120,
        max_depth=6,
        learning_rate=0.08,
        scale_pos_weight=scale_pos,
        random_state=42,
        eval_metric="logloss"
    )
    xgb_model.fit(X_train, y_train)
    y_pred_xgb = xgb_model.predict(X_test)
    xgb_acc = accuracy_score(y_test, y_pred_xgb)
    xgb_f1 = f1_score(y_test, y_pred_xgb)
    xgb_prec = precision_score(y_test, y_pred_xgb)
    xgb_rec = recall_score(y_test, y_pred_xgb)
    
    mlflow.log_metric("accuracy", xgb_acc)
    mlflow.log_metric("f1_score", xgb_f1)
    mlflow.log_metric("precision", xgb_prec)
    mlflow.log_metric("recall", xgb_rec)
    
    sig = infer_signature(X_train, xgb_model.predict(X_train))
    log_sklearn_safe(xgb_model, "model", signature=sig)
    xgb_run_id = run.info.run_id
    results_dict['Q3_XGBoost'] = {'accuracy': xgb_acc, 'f1': xgb_f1, 'precision': xgb_prec, 'recall': xgb_rec, 'run_id': xgb_run_id}
    print(f"Q3 XGBoost: Acc={xgb_acc:.4f}, F1={xgb_f1:.4f}, Rec={xgb_rec:.4f}")

with mlflow.start_run(run_name="q3_lightgbm_model") as run:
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
    
    mlflow.log_metric("accuracy", lgb_acc)
    mlflow.log_metric("f1_score", lgb_f1)
    mlflow.log_metric("precision", lgb_prec)
    mlflow.log_metric("recall", lgb_rec)
    
    sig = infer_signature(X_train, lgb_model.predict(X_train))
    log_sklearn_safe(lgb_model, "model", signature=sig)
    lgb_run_id = run.info.run_id
    results_dict['Q3_LightGBM'] = {'accuracy': lgb_acc, 'f1': lgb_f1, 'precision': lgb_prec, 'recall': lgb_rec, 'run_id': lgb_run_id}
    print(f"Q3 LightGBM: Acc={lgb_acc:.4f}, F1={lgb_f1:.4f}, Rec={lgb_rec:.4f}")

# 13. Question 4: Log Artifacts (Confusion Matrix & ROC)
print("\n--- Running Question 4: Confusion Matrix & ROC Artifact Logging ---")
with mlflow.start_run(run_name="q4_model_artifacts") as run:
    # Use best overall model
    y_pred_best = best_overall_model.predict(X_test)
    cm = confusion_matrix(y_test, y_pred_best)
    
    # Plot CM
    fig, ax = plt.subplots(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=False,
                xticklabels=['Low Quality (0)', 'High Quality (1)'],
                yticklabels=['Low Quality (0)', 'High Quality (1)'])
    plt.title(f'Confusion Matrix - {best_overall_model_type}')
    plt.xlabel('Predicted Label')
    plt.ylabel('True Label')
    plt.tight_layout()
    cm_path = "artifacts_output/confusion_matrix.png"
    plt.savefig(cm_path, dpi=150)
    plt.close()
    
    # Plot ROC
    y_probs = best_overall_model.predict_proba(X_test)[:, 1]
    fpr, tpr, _ = roc_curve(y_test, y_probs)
    roc_auc = auc(fpr, tpr)
    
    plt.figure(figsize=(6, 5))
    plt.plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC curve (AUC = {roc_auc:.3f})')
    plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('Receiver Operating Characteristic (ROC)')
    plt.legend(loc="lower right")
    plt.tight_layout()
    roc_path = "artifacts_output/roc_curve.png"
    plt.savefig(roc_path, dpi=150)
    plt.close()
    
    # Log artifacts to MLflow
    mlflow.log_artifact(cm_path, artifact_path="evaluation_plots")
    mlflow.log_artifact(roc_path, artifact_path="evaluation_plots")
    mlflow.log_metric("roc_auc", roc_auc)
    print(f"Logged artifacts {cm_path} and {roc_path} to MLflow run {run.info.run_id}")

# 14. Question 5: Model Aliasing (Champion vs Challenger)
print("\n--- Running Question 5: Model Aliasing Champion/Challenger ---")
# Register challenger version
challenger_version = mlflow.register_model(
    model_uri=f"runs:/{results_dict['Best_DT']['run_id']}/model",
    name=model_name
)

# Set champion alias to version 1 (or best RF) and challenger to version 2 (or best DT)
client.set_registered_model_alias(name=model_name, alias="champion", version=model_version.version)
client.set_registered_model_alias(name=model_name, alias="challenger", version=challenger_version.version)

print(f"Model Alias '@champion' assigned to Version {model_version.version}")
print(f"Model Alias '@challenger' assigned to Version {challenger_version.version}")

# Load model via alias
champ_model = mlflow.pyfunc.load_model(f"models:/{model_name}@champion")
champ_preds = champ_model.predict(X_test.iloc[:5])
print(f"Champion model predictions for first 5 samples:\n{champ_preds}")

# Summary DataFrame
df_summary = pd.DataFrame(results_dict).T
print("\n================ FINAL EXPERIMENT SUMMARY ================")
print(df_summary[['accuracy', 'f1', 'precision', 'recall']])
df_summary.to_csv("artifacts_output/experiment_summary.csv")
print("Saved summary to artifacts_output/experiment_summary.csv")

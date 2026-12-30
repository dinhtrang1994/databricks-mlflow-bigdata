# Chapter 7. Big Data Modeling and AI

## Unit 1. Machine Learning and Model

### 1.1. Machine Learning Basic
- What is Machine Learning?
- Artificial Intelligence vs. Machine Learning vs. Deep Learning
- Machine Learning Workflow (Problem Definition $\to$ Data Understanding $\to$ Data Preparation $\to$ Modeling $\to$ Evaluation $\to$ Deployment)
- Terminology and Definitions: Model, Training, Learning
- Model Parameters vs. Hyperparameters
- Loss Function & Objective Function
- Types of Machine Learning: Supervised, Unsupervised, Reinforcement Learning, Semi-Supervised Learning
- Supervised vs. Unsupervised Learning Comparison
- Which Algorithm to Choose?
- Supervised Learning Algorithms:
  - K-Nearest Neighbor (KNN) Algorithm
  - Support Vector Machines (SVM) Algorithm & Decision Boundaries
  - Decision Tree Algorithm (Splitting criteria, Information Gain, Gini Index)
  - Random Forest Algorithm (Ensemble learning, Bagging, Voting)
  - Naïve Bayes Algorithm (Conditional probability, Bayes Theorem)
  - Linear Regression (Independent vs. Dependent variables, Cost function, Gradient Descent)
  - Logistic Regression (Sigmoid activation, Odds ratio, Binary classification)
- Unsupervised Learning Algorithms:
  - K-Means Clustering (Centroids, Distance metrics, Iterative convergence)
  - Principal Component Analysis - PCA (Dimensionality reduction, Eigenvectors, Variance maximization)
- Generalization, Overfitting & Underfitting
- Training, Validation & Test Datasets
- Cross-Validation & K-Fold Cross-Validation
- Nested Cross-Validation
- Bias-Variance Trade-off
- Occam's Razor Principle in Model Selection

### 1.2. Machine Learning in Public Cloud
- AWS Machine Learning Stack Overview
- Amazon SageMaker Architecture & Capabilities
- Amazon SageMaker Studio
- Automate MLOps with Amazon SageMaker
- SageMaker Pipelines (CI/CD for Machine Learning)
- SageMaker Data Wrangler (Visual data preparation)
- SageMaker Ground Truth (Data labeling)
- ML Lineage Tracking & SageMaker Clarify (Model explainability & Bias detection)
- SageMaker Batch Transform & Real-time Endpoints
- Amazon SageMaker Built-in Algorithms
- Azure Machine Learning Architecture
- Azure Machine Learning Studio
- Managing Workspaces, Compute Instances & Clusters in Azure ML
- Azure Automated ML (AutoML) & Azure ML Designer
- Azure Cognitive Services (Pre-built AI APIs: Vision, Speech, Language, Decision)

### 1.3. Apache Spark ML Pipelines & Data Types
- What is Apache Spark for Machine Learning?
- Spark MLlib Overview & Architectural Evolution (RDD-based `spark.mllib` vs. DataFrame-based `spark.ml`)
- Spark DataFrames as the Foundation for ML Pipelines
- Data Types in Spark MLlib:
  - Local Vector: Dense Vector vs. Sparse Vector
  - LabeledPoint (Feature Vector + Label)
  - Local Matrix: Dense Matrix vs. Sparse Matrix
  - Distributed Matrix: RowMatrix, IndexedRowMatrix, CoordinateMatrix, BlockMatrix
- [Lab 1] Working with Azure Machine Learning
- [Lab 2] Working with SageMaker in AWS

---

## Unit 2. Apache Spark Machine Learning Library

### 2.1. Creating Spark MLlib Pipelines
- Spark MLlib Pipeline Concepts & Architecture
- Core Pipeline Components:
  - `DataFrame`: Uniform dataset abstraction with schema
  - `Transformer`: Data transformation (`transform()`)
  - `Estimator`: Algorithm fitting (`fit()`) returning a `Model` (`Transformer`)
  - `Pipeline`: Chaining multiple Transformers and Estimators in sequence
  - `PipelineModel`: Fitted pipeline for scoring and inference
  - `Evaluator`: Model evaluation metrics (`RegressionEvaluator`, `BinaryClassificationEvaluator`, `MulticlassClassificationEvaluator`)
- ML Workflow without Pipeline vs. with Pipeline Comparison
- Creating and Executing a Spark ML Pipeline in Python (PySpark)
- Saving and Loading Spark ML Pipelines for Production Deployment

### 2.2. Classification and Regression with Spark MLlib
- Machine Learning Recap in Spark MLlib
- Feature Engineering & Pre-Processing in Spark MLlib:
  - Text Processing: `Tokenizer`, `RegexTokenizer`, `StopWordsRemover`
  - Feature Extraction & Transformation: `Word2Vec`, `CountVectorizer`, `TF-IDF` (`HashingTF`, `IDF`)
  - Numeric Transformations: `VectorAssembler`, `StandardScaler`, `MinMaxScaler`, `StringIndexer`, `OneHotEncoder`
- Building Spark ML Pipelines with Pre-processing and Modeling Stages
- Classification with Spark MLlib:
  - Formal Definition of Classification (Binary vs. Multiclass)
  - Business Examples: Churn Prediction, Loan Approval, Student Employment
  - Classification Algorithms: `LogisticRegression`, `DecisionTreeClassifier`, `RandomForestClassifier`, `GBTClassifier`
  - Model Evaluation: ROC-AUC, PR-AUC, Accuracy, Precision, Recall, F1-Score
- Regression with Spark MLlib:
  - Formal Definition of Regression (Continuous target prediction)
  - Business Examples: Revenue Forecasting, Salary Prediction, Demand Estimation
  - Regression Algorithms: `LinearRegression`, `DecisionTreeRegressor`, `RandomForestRegressor`
  - Model Evaluation: RMSE, MSE, MAE, R² (Coefficient of Determination)
- Code Examples in PySpark for Logistic Regression and Linear Regression

### 2.3. Clustering and Collaborative Filtering
- Unsupervised Learning in Spark MLlib
- Clustering with Spark MLlib:
  - Business Applications of Clustering: Customer Segmentation, Anomaly Detection
  - K-Means Clustering Algorithm in PySpark (`KMeans`, `KMeansModel`)
  - Determining Optimal K: Silhouette Score and Elbow Method (Within Set Sum of Squared Errors - WSSSE)
  - Code Example in PySpark for K-Means Clustering
- Collaborative Filtering (Recommender Systems):
  - Overview of Recommendation Systems: Content-Based vs. Collaborative Filtering
  - User-Item Interaction Matrix (Explicit vs. Implicit Feedback)
  - Matrix Factorization using Alternating Least Squares (ALS) in PySpark MLlib
  - Recommending Items for Users and Users for Items
  - Cold-Start Strategy in Production
- [Lab 3] Build a Pipeline Machine Learning Application
- [Lab 4] Build a Logistic Regression Model
- [Lab 5] Build a Clustering Application
- [Lab 6] Build a Linear Regression Model

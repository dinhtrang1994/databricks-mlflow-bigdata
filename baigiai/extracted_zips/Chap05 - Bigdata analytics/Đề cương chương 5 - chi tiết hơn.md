# Chapter 5. Big Data Analytics
## Unit 1. Introduction to SQL
### 1.1. Creating Tables Using DDL
- What is DB?
- What is DBMS?
- Types of Database Systems
- File System
- Hierarchical DB
- Network DB
- Relational DB
- Object-oriented DB
- NoSQL
- Advantages of RDBMS
- RDBMS Features
- Database Design
- DBMS Key - Super & Candidate Key
- DBMS Key - Primary Key (PK)
- DBMS Key - Foreign Key (FK)
- Database Normalization
- What is SQL?
- Types of SQL Commands
- History of SQL
- What is SQL used for?
- SQL Commands
- SQL Process
- SQL Language Elements
- Data Definition Language
- How to Create / Delete Database
- How to Create Table
- Change Table Structure
- CREATE TABLE AS SELECT (CTAS)
- Data Types
- Numeric Data Types
- String Data Types
- Date & Time Data Types
- MariaDB Main Data Types

### 1.2. Managing Table Data with DML
- Data Manipulation Language
- CRUD (Create, Read, Update, Delete)
- UPDATE
- DELETE
- INSERT
- SELECT
- Order of Execution of SELECT
- WHERE Clause

### 1.3. Query Data with SQL
- JOIN
- Inner JOIN
- Outer JOIN - LEFT Outer Join
- Outer JOIN - RIGHT Outer Join
- Outer JOIN - FULL Outer Join
- Cross JOIN
- JOIN Operations
- Comparison and Logical Operators
- LIKE & Wildcards
- Regular Expressions (REGEXP)
- BETWEEN & IN
- GROUP BY
- Aggregate Function
- Single-row Function
- SUBSTRING() Function
- SUBQUERY

---

## Unit 2. Basic Analytics

### 2.1. Data Preprocessing and Basic Data Analysis with Apache Pig
- Data Analysis and Processing
- Apache Pig / Hive / Impala
- What is Pig?
- Why Pig?
- Pig vs. MapReduce
- Pig vs. SQL
- Pig Components and Architecture
- Grunt Shell
- Pig Scripts
- Pig Latin
- LOAD
- PigStorage
- DUMP & STORE
- DESCRIBE
- FILTER
- FOREACH ... GENERATE
- DISTINCT / LIMIT
- ORDER BY
- GROUP
- UNION
- Built-in Functions
- Review Questions

### 2.2. Basic Querying with Apache Hive and Impala
- What is Hive?
- What does Hive provide?
- Why Hive?
- Apache Hive Characteristics
- Version-specific Characteristics
- Why Hive in the Big Data Ecosystem?
- Hive 3.0 Architecture
- ACID Transactions in Hive 3
- LLAP & Tez: Faster Query Execution
- Best Practices with Hive 3.0
- What's New in Apache Hive 4.0
- Evolution to 4.x
- Apache Hive Metastore
- Retrieving Data from Apache Hive
- How Hive Works
- Hive Components
- Hive Service
- Hive CLI
- Beeline
- What is Apache Impala?
- Impala Query Data
- Apache Impala Architecture
- Apache Impala Components
- What's New in Impala 4.x
- Apache Impala - Impala Shell
- Apache Impala - HUE Editor
- Query Language for Hive, Impala
- HiveQL
- Databases in HDFS
- Tables
- Database Management
- Data Types
- CREATE Table
- DESCRIBE Table
- DROP Table & ALTER Table
- ALTER Table
- Query Data from Table
- Review Questions

---

## Unit 3. Advanced Analytics

### 3.1. Hive and Impala Data Management
- Choosing a File Format
- File Formats
- Using Parquet Format
- Using Parquet Format in Impala
- HiveQL Select Query
- Query Data from Table
- Sort & Distinct the Query
- Limiting Query Results
- Filter Results with WHERE
- Subqueries in the FROM Clause
- Subqueries in the WHERE Clause
- Querying and Inserting Data
- Loading Data
- Copy the File to the Table's LOCATION
- Query Output to a Table
- CREATE TABLE AS SELECT
- Writing Output to HDFS in Hive
- Saving to Multiple Directories
- Create and Delete a View
- Managing the Views
- Materialized Views in Hive

### 3.2. Complex Data and Relational Data Analysis
- Table Partitioning
- Partition Type
- Nested Partitions
- Hive Properties in Partitions
- Managing the Partitions
- Joins
- Inner Join
- Left Outer Join
- Right Outer Join
- Full Outer Join
- Left Semi Join
- Cross Join
- Built-in Functions
- Built-in Operators
- Using MAP Columns
- Using STRUCT Columns
- Aggregation and Windowing
- Built-in Aggregation Functions
- Windows
- Windowing Functions
- RANK Functions
- RANK and ROW_NUMBER Functions
- Other Windowing Functions
- Compare with Apache Hive and Impala
- Review Questions
- Regular Expression

### 3.3. Data Analysis on Cloud - AWS
- What is AWS Athena?
- Athena's Architecture & Technology
- Why Use Athena? Key Benefits
- Typical Use Cases for Athena
- Getting Started: Creating Tables & Queries
- Example: Analyzing S3 Server Access Logs
- Optimizing Performance in Athena
- Security & Governance
- Athena vs other AWS Services
- When NOT to use Athena
- When to Use Athena
- Amazon Redshift Overview
- Where Does Redshift Fit in AWS Analytics?
- Redshift Core Architecture
- The Role of the Cluster
- Provisioned vs Serverless
- Working with Data in Redshift
- Typical Use Cases
- Redshift vs Athena (High-Level View)

### 3.4. Data Analysis on Cloud - Azure
- What is Azure Synapse?
- Azure Synapse Analytics – Key Features
- Two Ways to Execute SQL in Synapse
- Azure Synapse Serverless SQL Overview
- When to Use Serverless SQL
- How to work with Serverless SQL
- Azure Synapse Dedicated SQL Pool Overview
- When to Use Dedicated SQL Pool
- How Dedicated SQL Pool Works
- Serverless SQL vs Dedicated SQL Pool
- Apache Spark Pool in Azure Synapse
- Azure Synapse Workspace
- What is Synapse Studio?
- Summary

### 3.5. Data Analysis on Cloud - Databricks
- Databricks Lakehouse
- What is a Lakehouse?
- Traditional vs. Lakehouse Architecture
- Databricks Platform Overview
- Key Benefits of Databricks Lakehouse
- Lakehouse Data Pipeline
- Ingestion: The First Step in the Pipeline
- File Upload
- External Volumes
- COPY INTO: Bulk Load from Cloud
- Auto Loader: Incremental & Scalable
- Lakeflow Connect: Managed ETL Connectors
- Ingestion Best Practices
- Unity Catalog: Centralized Governance
- Fine-Grained Access Control
- Data Lineage & Audit Logging
- PII Detection & Data Classification
- Delta Lake & Data Organization
- Delta Lake: Storage Layer Innovation
- Managed vs External Tables
- Transformation & Orchestration
- Notebooks: Development Foundation
- SQL Transformations
- Lakeflow Pipelines: Orchestrated ETL
- Jobs: Scheduled Execution & Monitoring
- Analytics & Querying
- SQL Warehouses: Optimized Query Engines
- Query Optimization & Photon
- Data Intelligence
- Genie: AI-Powered Query Assistant
- AI/BI Features: Embedded Intelligence
- Mosaic AI & MLflow on Databricks
- Visualization & Dashboards
- Dashboards: Interactive Visualizations
- Alerts & Notifications
- Advanced Delta Table Features
- Time Travel: Query Historical Versions
- OPTIMIZE & VACUUM: File Management
- MERGE: Upsert & Complex Updates

---

## Unit 4. Streaming Data Analysis Architecture

### 4.1. Lambda Architecture
- The Restrictions of CAP Theorem
- Origins of Lambda Architecture
- Has the CAP theorem been beaten?
- Can we get really close though?
- The Batch Layer
- Batch Layer Precompute Example
- The Speed Layer or Real-time Layer
- The Serving Layer
- What is Lambda Architecture?
- Low-Latency Analytics Architecture
- High-Throughput Analytics Architecture
- Fault-Tolerant Lambda Architecture
- Lambda Architecture Steps

### 4.2. Kappa Architecture
- The Good, The Bad, and The Ugly
- The Origin of Kappa Architecture
- A New Approach to Databases
- Real-Time Streaming Data - Fundamentals
- Unbounded Data Streams
- Bounded Data Streams
- Streaming on Lambda Architecture
- Apache Kafka Topics as Commit Logs
- Kappa on Kafka - Step by Step
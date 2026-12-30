Dưới đây là danh sách các đề mục đã được lược bỏ các mục trùng lặp (ví dụ: giữ lại `Types of Index in MongoDB` chung, không tách (1/2), (2/2)). Các mục con như "HBase Shell Usage (1/2)" cũng được gộp lại thành một mục duy nhất. 

Trình bày dạng Markdown để bạn dễ dàng copy:

---

# Chapter 4. Big Data Storage

## Unit 1. Data Storage Alternatives

### 1.1. On-Premise Storage
- When Hadoop was Young
- Hadoop HDFS
- Apache HBase - the Hadoop NoSQL
- Hadoop Matures
- Kudu Design Goals to Meet the Gap
- Kudu's Place in the Hadoop Ecosystem
- What Kudu is NOT
- Kudu Basic Design
- Column Data Storage
- Tables and Tablets
- Master Slave Architecture
- Leader Follower Architecture
- Raft Consensus Algorithm
- Client Read/Write Access Pattern
- Fault Tolerance
- Real-time Analytics Example
- Real-time Analytics Issues
- Real-time Analytics with Kudu
- Kudu Use Case - Streaming Input
- Kudu Use Case - Time Series Applications
- Kudu Use Case - Predictive Modeling
- Kudu Use Case - Integrate Legacy Systems
- Why Erasure Coding Storage?
- Example EC Storage Using XOR Coding
- Striping Data Blocks
- Striped Data with Parity Blocks
- Comparison of Codec Algorithms
- Using EC Storage

### 1.2. Public Cloud Storage
- AWS Storage Services Overview
- Amazon S3
- Use Case with Amazon S3
- Data Warehousing with Amazon S3
- Buckets
- Objects
- Keys
- Regions
- S3 Bucket Naming Rules
- Accessing a Bucket
- Deleting a Bucket
- S3 Storage Classes
- Azure Storage Services
- Storage Account Overview
- Core Storage Services
- Azure Blob Storage
- Blob Storage Resources
- Storage Resources - Storage Account
- Storage Resources - Containers
- Storage Resources - Blobs
- Azure Data Lake Storage Gen2
- ADLS Gen2 for Big Data Requirements
- Key Features of Data Lake Storage Gen2
- Blob Storage Service
- LRS (Local Redundant Storage)
- ZRS (Zone Redundant Storage)
- GRS (Geo Redundant Storage)
- RA-GRS
- Types of Storage

### 1.3. Storage Types & Typical Use Cases
- Storage Types Overview & Mapping
- On-Prem Storage Use Cases
- Cloud Storage Types
- Hot / Warm / Cold Tiering

---

## Unit 2. NoSQL

### 2.1. NoSQL Overview
- What is NoSQL?
- Brief History of NoSQL
- Characteristics of NoSQL
- NoSQL vs. HDFS
- Relational (SQL) vs. NoSQL Database
- Important Aspect of RDBMS - ACID
- Advantages of NoSQL over RDBMS
- Disadvantages of NoSQL over RDBMS
- When to Use NoSQL
- Features of NoSQL
- What is CAP Theorem?
- CAP Theorem in Database
- Consistency & Partition - Tolerance
- Availability & Partition - Tolerance
- Types of NoSQL DB
- Characteristics by Type of NoSQL DB
- Key-value Stores
- Document Database
- Column Database
- Graph Database
- Summary for NoSQL Data Store
- From On-Prem NoSQL to Cloud-Native
- Cloud-Native & Managed NoSQL
- NoSQL for Microservices & Streaming
- CDC Pipeline: From NoSQL to Lakehouse
- Lakehouse Layered Architecture
- Use Cases of NoSQL + Lakehouse
- End-to-End Data Flow: Ingestion → NoSQL → Lakehouse → BI/ML
- Reference Architecture Diagram Notes

### 2.2. Apache HBase
- What is HBase?
- HBase Terminology
- HBase Overview
- HBase Rows
- HBase Columns
- HBase Column Families
- HBase Tables
- Storing Data in Tables
- HBase Components
- Daemon and Service in HBase Cluster
- HBase Regions and Region Servers
- HBase Shell Basics
- HBase Shell Usage
- Shell Command
- Shell Scripting
- HBase Operations on Table
- Table Creation
- Data Manipulation Command
- Create Data
- Read Data
- Scan & Count Data
- Delete Data
- Versions
- Key Design Tradeoff
- VERSIONS & TTL (Time-To-Live)
- Hive and HBase
- Using Hive with HBase
- HBase 2.x-3.x: Evolution Overview
- Key Enhancements in HBase 2.x
- Direction of HBase 3.x
- Industry Use Case - Uber (Location & Session Data)

### 2.3. Cassandra
- Cassandra Definition
- Key Features
- Elastic Scalability
- High Availability and Fault Tolerance
- Distributed and Decentralized
- Tunable Consistency
- Column-oriented Store
- CQL - An SQL-like Query Interface
- Where to Use Cassandra
- Cassandra - Real-world Use Cases
- Cassandra Terminology
- Cassandra Data Structure
- Write/Read Data Flow
- Write Path
- Read Path
- Delete Data
- What is CQL?
- Data Types
- Built-in Data Type
- Collection Data Type
- User-defined Data Type (UDT)
- CQL Key
- Data Definition Command
- Common Definitions
- Keyspace Creation
- Create Table
- Data Manipulation Command
- Cloud & Serverless Operations
- Evolution to 5.0 (2024)
- Cassandra Environment in the Exercise
- Cassandra Environment

### 2.4. MongoDB
- What is MongoDB?
- MongoDB Overview
- Where to Use MongoDB
- MongoDB Common Terminology
- Data Model in MongoDB
- MongoDB Features
- Why MongoDB
- Ad-Hoc Query
- Replication (Replica set)
- Sharding
- Schema-less
- Aggregation Framework
- Aggregation Pipeline
- Aggregation Expression
- Aggregation Example
- Indexing
- Types of Index in MongoDB
- Capped Collection
- Grid File System
- Evolution to MongoDB 8.x – Overview
- MongoDB 8.x – Sharding & Scalability
- MongoDB 8.x: Query Control & Observability
- MongoDB 8.x – Security & Data Protection
- MongoDB Version Comparison : MongoDB 8.x
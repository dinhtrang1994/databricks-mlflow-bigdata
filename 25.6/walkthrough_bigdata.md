# Walkthrough: Big Data Stack Setup via Docker Compose

We have successfully configured and deployed a complete local Big Data ecosystem on your machine using Docker Compose. All containers are up, running, and healthy.

---

## 1. Directory Structure

A new folder [bigdata-stack](file:///d:/Ai/BD2/25.6/bigdata-stack) has been created containing:
* **[docker-compose.yml](file:///d:/Ai/BD2/25.6/bigdata-stack/docker-compose.yml)**: The multi-container service definition file.
* **[hadoop.env](file:///d:/Ai/BD2/25.6/bigdata-stack/hadoop.env)**: Shared configurations for HDFS and YARN.
* **[presto/catalog/hive.properties](file:///d:/Ai/BD2/25.6/bigdata-stack/presto/catalog/hive.properties)**: Catalog connector schema for Presto to read Hive metadata.

---

## 2. Web Interfaces & Port Mapping

You can now monitor each of the services directly from your web browser:

| Big Data Service | Local URL / Access Port | Internal Service Port | Description |
| :--- | :--- | :--- | :--- |
| **HDFS NameNode** | [http://localhost:9870](http://localhost:9870) | `9870` | HDFS cluster health & file browser |
| **YARN ResourceManager** | [http://localhost:8088](http://localhost:8088) | `8088` | Cluster jobs scheduler & status monitor |
| **Spark Master** | [http://localhost:8082](http://localhost:8082) | `8080` | Spark engine master portal |
| **Spark Worker** | [http://localhost:8081](http://localhost:8081) | `8081` | Spark worker logs & task allocations |
| **Presto Coordinator** | [http://localhost:8089](http://localhost:8089) | `8080` | Presto query execution engine UI |
| **Hive Server** | `localhost:10000` | `10000` | JDBC/Thrift endpoint for queries |
| **Hive Web UI** | `localhost:10002` | `10002` | Status web console for HiveServer2 |

---

## 3. Deployment Summary

All 10 services were verified using `docker ps`:
* **HDFS NameNode**: Running (`namenode`)
* **HDFS DataNode**: Running (`datanode`)
* **YARN ResourceManager**: Running (`resourcemanager`)
* **YARN NodeManager**: Running (`nodemanager`)
* **Spark Master**: Running (`spark-master` using `bitnamilegacy/spark:3.3.0`)
* **Spark Worker**: Running (`spark-worker` using `bitnamilegacy/spark:3.3.0`)
* **PostgreSQL Metastore DB**: Running (`postgres-metastore`)
* **Hive Metastore**: Running (`hive-metastore`)
* **Hive Server2**: Running (`hive-server`)
* **Presto Coordinator**: Running (`presto-coordinator` using `prestodb/presto:latest`)

---

## 4. Useful Operations

### Starting/Stopping the Stack
Navigate to your stack folder: `d:\Ai\BD2\25.6\bigdata-stack` in your terminal:
* **Stop all services**:
  ```bash
  docker compose down
  ```
* **Start all services**:
  ```bash
  docker compose up -d
  ```

### Interacting with HDFS CLI
To list files on your local HDFS:
```bash
docker exec -it namenode hdfs dfs -ls /
```

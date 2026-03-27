# 📊 End-to-End Stock Market Data Engineering Platform (AWS)

## 🚀 Overview

This project demonstrates a **scalable end-to-end data engineering pipeline** built on AWS for analyzing stock market data. It supports both **batch and streaming ingestion**, processes data using a **Medallion Architecture (Bronze → Silver → Gold)**, and delivers insights through **Power BI dashboards**.

---

## 🏗️ Architecture

The system is designed to handle both historical and real-time stock market data:

### 🔹 Batch Pipeline

* Source: NSE historical CSV data
* Ingestion: AWS S3 (Bronze Layer)
* Processing: AWS Glue (PySpark)
* Storage: S3 (Silver - Parquet)
* Analytics: Athena (Gold Layer)
* Visualization: Power BI

### 🔹 Streaming Pipeline

* Source: Real-time stock data
* Ingestion: Kinesis Data Streams
* Delivery: Kinesis Firehose → S3 (Bronze)
* Processing: AWS Glue ETL
* Storage: S3 (Silver)
* Analytics: Athena (Gold)
* Visualization: Power BI

---

## ⚙️ Tech Stack

| Layer         | Tools Used         |
| ------------- | ------------------ |
| Ingestion     | AWS S3, Kinesis    |
| Processing    | AWS Glue (PySpark) |
| Storage       | S3 (Data Lake)     |
| Query Engine  | Athena             |
| Catalog       | Glue Data Catalog  |
| Visualization | Power BI           |

---

## 🔄 Data Pipeline

### 📥 Batch Processing

* Ingested 1-year NSE & Nifty50 data into Bronze layer
* Cleaned and transformed data using Glue ETL
* Converted to Parquet format for optimized querying
* Created Gold tables:

  * Daily Summary
  * Monthly Summary
  * Moving Average
  * Daily Returns

---

### ⚡ Streaming Processing

* Real-time ingestion using Kinesis Data Streams
* Data delivered to S3 using Firehose
* Processed via Glue ETL
* Stored in Parquet format (Silver layer)
* Aggregated using Athena into Gold tables

---

## 📊 Dashboard Insights

### Dashboard 1: NSE Index Analysis

* Price trends over time
* Volume analysis
* Moving averages

### Dashboard 2: Nifty50 Analysis

* Stock-wise performance
* Industry-level insights
* Comparative analytics

---

## 🧠 Key Highlights

* Implemented **Medallion Architecture (Bronze → Silver → Gold)**
* Built both **batch and streaming pipelines**
* Optimized performance using **Parquet + Athena**
* Integrated AWS data pipeline with **Power BI dashboards**
* Designed scalable and modular architecture

---

## 📂 Project Structure

```
batch-pipeline/        → Batch ETL & Athena queries  
streaming-pipeline/    → Kinesis + Streaming ETL  
powerbi-dashboard/     → Dashboard (.pbix file)  
architecture/          → Architecture diagram  
docs/                  → Screenshots & documentation  
```

---

## 🧠 Learnings

* End-to-end pipeline design on AWS
* Handling structured & streaming data
* Query optimization using columnar formats
* Real-time ingestion with Kinesis
* BI integration with Athena

---

## 🔮 Future Enhancements

* Kafka-based real-time streaming
* ML models for stock prediction
* Alert system for price thresholds
* Automated orchestration (Airflow)

---

## 👤 Author

**Aditya Anjankar**

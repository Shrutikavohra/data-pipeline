# 📊 Data Pipeline Project (Batch + Streaming)

## 🚀 Overview

This project implements a **production-style data pipeline** that ingests, processes, validates, and serves data for analytics.

It combines:

* 📦 Batch data from transactional systems
* ⚡ Streaming event data
* 📊 Analytics-ready tables for reporting

---

## 🏗️ Architecture

```
        Batch CSV Files         Streaming Events (JSON)
              │                         │
              ▼                         ▼
        Ingestion Layer (Python Scripts)
                      │
                      ▼
              Raw Tables (PostgreSQL)
                      │
                      ▼
             Transformation Layer (SQL)
                      │
                      ▼
        Curated Tables (Dimensions + Facts)
                      │
                      ▼
            Analytics & Reporting Queries
```

---

## 🛠️ Tech Stack

* **Python** → Data ingestion & processing
* **PostgreSQL** → Data warehouse
* **SQL** → Data transformation
* **Prefect** → Workflow orchestration
* **Pandas** → Data handling

---

## 📂 Project Structure

```
data_pipeline/
│
├── ingestion.py          # Load batch + streaming data
├── transform.sql         # SQL transformations
├── quality_checks.py     # Data validation
├── pipeline.py           # Orchestration (Prefect)
├── requirements.txt
├── docker-compose.yml
│
└── data/
    ├── users.csv
    ├── accounts.csv
    ├── payments.csv
    └── events.json
```

---

## ⚙️ Setup Instructions

### 1. Start PostgreSQL (Docker)

```
docker-compose up -d
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Run Pipeline

```
python pipeline.py
```

---

## 🔄 Pipeline Workflow

1. **Ingestion**

   * Load CSV & JSON data into raw tables
   * Handles batch and simulated streaming data

2. **Transformation**

   * Cleans and transforms raw data
   * Creates:

     * `dim_users`
     * `dim_accounts`
     * `fact_events`
     * `fact_payments`
     * `agg_daily_product_usage`

3. **Data Quality Checks**

   * Ensures:

     * No duplicate primary keys
     * No null critical fields
     * Valid event types
   * Fails pipeline if checks fail

---

## 🧹 Data Cleaning Logic

* Remove NULL `user_id`
* Deduplicate events
* Filter invalid `event_type`
* Handle incorrect timestamps
* Ensure referential integrity

---

## 📊 Analytics Queries

### Daily Active Users

```sql
SELECT DATE(event_time), COUNT(DISTINCT user_id)
FROM fact_events
GROUP BY 1;
```

### Event Volume

```sql
SELECT event_type, COUNT(*) 
FROM fact_events 
GROUP BY 1;
```

### Payment Success Rate

```sql
SELECT 
  DATE(payment_date),
  AVG(CASE WHEN payment_status='success' THEN 1 ELSE 0 END)
FROM fact_payments
GROUP BY 1;
```

---

## ⚡ Performance Optimizations

* Incremental processing design (can be extended)
* Deduplication using DISTINCT
* Efficient filtering in SQL
* Indexed key columns (recommended)

---

## 🧪 Data Quality Checks

* Primary key uniqueness
* Non-null critical fields
* Valid categorical values
* Data freshness checks

---

## 📌 Assumptions

* Small dataset for demo purposes
* PostgreSQL used as warehouse
* Streaming simulated using JSON file

---

## 🚀 Future Improvements

* Airflow orchestration
* dbt models & tests
* Incremental loading
* CI/CD pipeline
* Real-time streaming (Kafka)

---

## 📸 Output Evidence

* Tables created in PostgreSQL
* Successful pipeline execution logs
* Cleaned and validated datasets

---

## 🎯 Conclusion

This pipeline demonstrates:

* End-to-end data engineering workflow
* Production-ready design principles
* Clean, maintainable, and scalable architecture

---

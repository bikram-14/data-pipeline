# Sales Data Pipeline

A small data engineering repo: SQL, PySpark, Airflow DAGs, config and tests.
It processes sample orders: raw CSV -> bronze -> silver (clean) -> gold (daily sales).

## Folders

```
sales-data-pipeline/
├── config/config.yaml        settings (paths, database name)
├── data/raw/                 sample input files (orders.csv, customers.csv)
├── sql/
│   ├── ddl/                  create tables
│   ├── dml/                  insert sample data
│   └── transformations/      clean_orders.sql, daily_sales.sql
├── spark/                    PySpark jobs: bronze_load.py, silver_clean.py, gold_daily_sales.py
├── utils/                    common functions: config, logger, spark session, database, transforms
├── dags/                     Airflow DAGs
├── tests/                    pytest tests
├── practice/                 files used for Git practice
├── .env.example              template for passwords (copy to .env)
├── requirements.txt
└── .gitignore
```

## Setup

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

## Run Spark jobs (from the repo root)

```
python spark/bronze_load.py
python spark/silver_clean.py
python spark/gold_daily_sales.py
```

## Run SQL (MySQL)

```
python -m utils.db_utils sql/ddl/create_tables.sql
python -m utils.db_utils sql/dml/insert_data.sql
python -m utils.db_utils sql/transformations/clean_orders.sql
python -m utils.db_utils sql/transformations/daily_sales.sql
```

## Tests

```
pytest
```

## Rules

1. Never commit `.env` (passwords).
2. Never work on `main` directly: create a branch, push, raise a pull request.

"""Airflow DAG: run the SQL transformations every day.   clean_orders >> daily_sales"""
import os
from datetime import datetime, timedelta

from airflow import DAG

try:
    from airflow.providers.standard.operators.bash import BashOperator   # Airflow 3
except ImportError:
    from airflow.operators.bash import BashOperator                      # Airflow 2

PROJECT_HOME = os.environ.get("PROJECT_HOME", os.path.expanduser("~/sales-data-pipeline"))

with DAG(
    dag_id="sql_sales_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="0 2 * * *",
    catchup=False,
    default_args={"owner": "data-engineering", "retries": 1, "retry_delay": timedelta(minutes=5)},
) as dag:

    clean = BashOperator(
        task_id="clean_orders",
        bash_command=f"cd {PROJECT_HOME} && python -m utils.db_utils sql/transformations/clean_orders.sql")
    daily = BashOperator(
        task_id="daily_sales",
        bash_command=f"cd {PROJECT_HOME} && python -m utils.db_utils sql/transformations/daily_sales.sql")

    clean >> daily

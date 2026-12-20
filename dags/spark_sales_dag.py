"""Airflow DAG: run the 3 Spark jobs every day.   bronze >> silver >> gold"""
import os
from datetime import datetime, timedelta

from airflow import DAG

try:
    from airflow.providers.standard.operators.bash import BashOperator   # Airflow 3
except ImportError:
    from airflow.operators.bash import BashOperator                      # Airflow 2

PROJECT_HOME = os.environ.get("PROJECT_HOME", os.path.expanduser("~/sales-data-pipeline"))

with DAG(
    dag_id="spark_sales_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="0 3 * * *",
    catchup=False,
    default_args={"owner": "data-engineering", "retries": 1, "retry_delay": timedelta(minutes=5)},
) as dag:

    bronze = BashOperator(task_id="bronze_load", bash_command=f"cd {PROJECT_HOME} && python spark/bronze_load.py")
    silver = BashOperator(task_id="silver_clean", bash_command=f"cd {PROJECT_HOME} && python spark/silver_clean.py")
    gold = BashOperator(task_id="gold_daily_sales", bash_command=f"cd {PROJECT_HOME} && python spark/gold_daily_sales.py")

    bronze >> silver >> gold

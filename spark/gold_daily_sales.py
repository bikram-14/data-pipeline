"""Gold: sales per day.

Run from the repo root:  python spark/gold_daily_sales.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.config_loader import get_path          # noqa: E402
from utils.logger import get_logger               # noqa: E402
from utils.spark_session import get_spark         # noqa: E402
from utils.transforms import daily_sales         # noqa: E402

log = get_logger("gold_daily_sales")
spark = get_spark()

silver = spark.read.parquet(f"{get_path('silver')}/orders")
gold = daily_sales(silver-process-dev2)
gold.write.mode("overwrite").parquet(f"{get_path('gold')}/daily_sales")
gold.show()
log.info("gold daily_sales: %s rows", gold.count())

spark.stop()

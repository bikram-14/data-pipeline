"""Silver: clean the bronze orders.

Run from the repo root:  python spark/silver_clean.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.config_loader import get_path          # noqa: E402
from utils.logger import get_logger               # noqa: E402
from utils.spark_session import get_spark         # noqa: E402
from utils.transforms import clean_orders         # noqa: E402

log = get_logger("silver_clean")
spark = get_spark()

orders = spark.read.parquet(f"{get_path('bronze')}/orders")
silver = clean_orders(orders)
silver.write.mode("overwrite").parquet(f"{get_path('silver')}/orders")
log.info("silver orders: %s rows", silver.count())

spark.stop()

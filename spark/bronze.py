"""Bronze: read the raw CSV files and save them as they are (Parquet).

Run from the repo root:  python spark/bronze_load.py
--- 2026-12-21--  removed cutoemr table
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.config_loader import get_path          # noqa: E402
from utils.logger import get_logger               # noqa: E402
from utils.spark_session import get_spark         # noqa: E402

log = get_logger("bronze_load")
spark = get_spark()

for name in ["orders"]:
    df = spark.read.option("header", "true").option("inferSchema", "true").csv(f"{get_path('raw')}/{name}.csv")
    df.write.mode("overwrite").parquet(f"{get_path('bronze')}/{name}")
    log.info("bronze %s: %s rows", name, df.count())

spark.stop()
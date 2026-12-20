"""Create the SparkSession (local mode)."""
from pyspark.sql import SparkSession

from utils.config_loader import load_config


def get_spark():
    spark = (SparkSession.builder
             .appName(load_config()["app_name"])
             .master("local[*]")
             .config("spark.ui.showConsoleProgress", "false")
             .getOrCreate())
    spark.sparkContext.setLogLevel("ERROR")
    return spark

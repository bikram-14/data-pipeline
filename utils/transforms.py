"""Business logic of the pipeline: small functions, DataFrame in -> DataFrame out."""
from pyspark.sql import functions as F


def clean_orders(df):
    """Trim + upper the status, remove duplicate orders, drop rows without quantity, add total_amount."""
    return (df.withColumn("status", F.upper(F.trim("status")))
              .dropDuplicates(["order_id"])
              .filter(F.col("quantity").isNotNull())
              .withColumn("total_amount", F.col("quantity") * F.col("price")))


def daily_sales(df):
    """Orders and sales per day (COMPLETED orders only)."""
    return (df.filter(F.col("status") == "COMPLETED")
              .groupBy("order_date")
              .agg(F.count("*").alias("total_orders"),
                   F.sum("total_amount").alias("total_sales"))
              .orderBy("order_date"))

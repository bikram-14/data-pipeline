from utils.transforms import clean_orders, daily_sales

COLUMNS = ["order_id", "customer_id", "product", "quantity", "price", "order_date", "status"]


def make_orders(spark):
    return spark.createDataFrame([
        (1, 101, "Laptop", 1, 1000, "2026-12-01", " completed"),
        (1, 101, "Laptop", 1, 1000, "2026-12-01", " completed"),    # duplicate
        (2, 102, "Mouse", 2, 500, "2026-12-01", "COMPLETED"),
        (3, 103, "Mouse", None, 500, "2026-12-01", "completed"),    # no quantity
        (4, 104, "Mouse", 1, 500, "2026-12-02", "cancelled"),
    ], COLUMNS)


def test_clean_orders(spark):
    result = clean_orders(make_orders(spark))
    assert result.count() == 3                                    # duplicate and null quantity removed
    statuses = {r["status"] for r in result.collect()}
    assert statuses == {"COMPLETED", "CANCELLED"}
    assert "total_amount" in result.columns


def test_daily_sales(spark):
    result = daily_sales(clean_orders(make_orders(spark))).collect()
    assert len(result) == 1                                       # only 2026-12-01 has completed orders
    assert result[0]["total_orders"] == 2
    assert result[0]["total_sales"] == 2000

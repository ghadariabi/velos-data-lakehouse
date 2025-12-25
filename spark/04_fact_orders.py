from pyspark.sql import SparkSession
from pyspark.sql.functions import col, year, month

spark = SparkSession.builder.appName("FactOrders").getOrCreate()

# ======================
# LOAD DIMENSIONS & ORDERS
# ======================
orders = spark.read.parquet("../data/clean/orders").alias("o")
bikes = spark.read.parquet("../data/clean/bikes").alias("b")
customers = spark.read.parquet("../data/clean/customers").alias("c")

# ======================
# JOIN LOGIC
# ======================
fact_orders = (
    orders
    .join(bikes, col("o.product_id") == col("b.bike_id"), "inner")
    .join(customers, col("o.customer_id") == col("c.customer_id"), "inner")
    .select(
        col("o.order_id"),
        col("o.order_line"),
        col("o.order_date"),

        #  Foreign keys (dimensions)
        col("b.bike_id").alias("bike_id"),
        col("c.customer_id").alias("customer_id"),

        #  Measures
        col("o.quantity"),
        col("b.price"),
        (col("o.quantity") * col("b.price")).alias("total_amount"),

        #  Partition columns
        year(col("o.order_date")).alias("year"),
        month(col("o.order_date")).alias("month")
    )
)

# ======================
# WRITE FACT TABLE
# ======================
fact_orders.write \
    .mode("overwrite") \
    .partitionBy("year", "month") \
    .parquet("../data/datamart/fact_orders")

# ======================
# LOGS (IMPORTANT)
# ======================
print("FACT_ORDERS CREATED")
print("Nombre de lignes :", fact_orders.count())
fact_orders.printSchema()

spark.stop()

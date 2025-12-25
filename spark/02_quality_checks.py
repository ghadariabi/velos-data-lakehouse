from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("DataQuality").getOrCreate()

orders = spark.read.parquet("../data/clean/orders")
bikes = spark.read.parquet("../data/clean/bikes")

total_orders = orders.count()

# Doublons + valeurs nulles
orders_valid = (
    orders
    .dropDuplicates()
    .filter(col("order_id").isNotNull())
    .filter(col("customer_id").isNotNull())
    .filter(col("product_id").isNotNull())
    .filter(col("order_date").isNotNull())
)

# Cohérence orders ↔ bikes
orders_valid = orders_valid.join(
    bikes.select("bike_id"),
    orders_valid.product_id == bikes.bike_id,
    "inner"
)

valid_orders = orders_valid.count()
rejected_orders = total_orders - valid_orders

print("=== INDICATEURS QUALITÉ ===")
print(f"Total orders       : {total_orders}")
print(f"Orders valides     : {valid_orders}")
print(f"Orders rejetées    : {rejected_orders}")
print(f"Taux rejet (%)    : {round(rejected_orders/total_orders*100,2)}")

orders_valid.write.mode("overwrite").parquet("../data/clean/orders_qc")

spark.stop()

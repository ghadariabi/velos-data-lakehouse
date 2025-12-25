from pyspark.sql import SparkSession
from pyspark.sql.types import *
from pyspark.sql.functions import col, regexp_replace, to_date

from pyspark.sql.functions import (
    col, trim, try_to_date, count, when
)



spark = SparkSession.builder.appName("IngestRawCSV").getOrCreate()
BASE_PATH = "../data/raw"

# ======================
# SCHEMA DEFINITIONS
# ======================
schema_bikes = StructType([
    StructField("bike_id", IntegerType(), False),
    StructField("model", StringType(), True),
    StructField("category1", StringType(), True),
    StructField("category2", StringType(), True),
    StructField("frame", StringType(), True),
    StructField("price", DoubleType(), True)
])

schema_bikeshops = StructType([
    StructField("shop_id", IntegerType(), False),
    StructField("shop_name", StringType(), True),
    StructField("city", StringType(), True),
    StructField("state", StringType(), True),
    StructField("latitude", StringType(), True),
    StructField("longitude", StringType(), True)
])

schema_customers = StructType([
    StructField("customer_id", IntegerType(), False),
    StructField("Prefix", StringType(), True),
    StructField("FirstName", StringType(), True),
    StructField("LastName", StringType(), True),
    StructField("BirthDate", StringType(), True),
    StructField("MaritalStatus", StringType(), True),
    StructField("Gender", StringType(), True),
    StructField("EmailAddress", StringType(), True),
    StructField("AnnualIncome", IntegerType(), True),
    StructField("TotalChildren", IntegerType(), True),
    StructField("EducationLevel", StringType(), True),
    StructField("Occupation", StringType(), True),
    StructField("HomeOwner", StringType(), True)
])

schema_orders = StructType([
    StructField("order_id", IntegerType(), False),
    StructField("order_line", IntegerType(), False),
    StructField("order_date", StringType(), True),
    StructField("customer_id", IntegerType(), True),
    StructField("product_id", IntegerType(), True),
    StructField("quantity", IntegerType(), True)
])

# ======================
# BIKES
# ======================
bikes = (
    spark.read
    .option("header", True)
    .option("delimiter", ";")
    .schema(schema_bikes)
    .csv(f"{BASE_PATH}/bikes/bikes.csv")
)
print("\n===== BIKES =====")
print("Nombre de lignes injectées :", bikes.count())
bikes.printSchema()

bikes.write.mode("overwrite").parquet("../data/clean/bikes")

# ======================
# BIKESHOPS
# ======================
bikeshops = (
    spark.read
    .option("header", True)
    .option("delimiter", ";")
    .schema(schema_bikeshops)
    .csv(f"{BASE_PATH}/bikeshops/bikeshops.csv")
)

bikeshops = (
    bikeshops
    .withColumn("latitude", regexp_replace("latitude", ",", ".").cast("double"))
    .withColumn("longitude", regexp_replace("longitude", ",", ".").cast("double"))
)

print("\n===== BIKESHOPS =====")
print("Nombre de lignes injectées :", bikeshops.count())
bikeshops.printSchema()

bikeshops.write.mode("overwrite").parquet("../data/clean/bikeshops")

# ======================
# CUSTOMERS
# ======================
customers = (
    spark.read
    .option("header", True)
    .schema(schema_customers)
    .csv(f"{BASE_PATH}/customers/customers.csv")
)

customers = customers.withColumn(
    "birth_date",
        try_to_date(trim(col("BirthDate")), "dd/MM/yyyy")
)

print("\n===== CUSTOMERS =====")
print("Nombre de lignes injectées :", customers.count())
customers.printSchema()

customers.write.mode("overwrite").parquet("../data/clean/customers")

# ======================
# ORDERS
# ======================
orders_raw = (
    spark.read
    .option("header", True)
    .option("sep", ";")
    .csv(f"{BASE_PATH}/orders/orders.csv")
)

orders = orders_raw.drop("_c0").toDF(
    "order_id",
    "order_line",
    "order_date",
    "customer_id",
    "product_id",
    "quantity"
)

orders = (
    orders
    .withColumn("order_date", try_to_date("order_date", "M/d/yyyy"))
)

print("\n===== ORDERS =====")
print("Nombre de lignes injectées :", orders.count())
orders.printSchema()

orders.write.mode("overwrite").parquet("../data/clean/orders")

spark.stop()

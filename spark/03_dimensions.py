from pyspark.sql import SparkSession
from pyspark.sql.functions import year, month, quarter, dayofweek, date_format, col

spark = SparkSession.builder.appName("BuildDimensions").getOrCreate()

bikes = spark.read.parquet("../data/clean/bikes")
customers = spark.read.parquet("../data/clean/customers")
bikeshops = spark.read.parquet("../data/clean/bikeshops")
orders = spark.read.parquet("../data/clean/orders_qc")

# ======================
# DIM_BIKES
# ======================
dim_bikes = bikes.select(
    "bike_id",
    "model",
    "category1",
    "category2",
    "frame",
    "price"
)

dim_bikes.write.mode("overwrite").parquet("../data/datamart/dim_bikes")

# ======================
# DIM_CUSTOMERS
# ======================
dim_customers = customers.select(
    col("customer_id"),
    col("FirstName").alias("first_name"),
    col("LastName").alias("last_name"),
    col("Gender").alias("gender"),
    col("EducationLevel").alias("education_level"),
    col("Occupation").alias("occupation"),
    col("AnnualIncome").alias("annual_income")
)

dim_customers.write.mode("overwrite").parquet("../data/datamart/dim_customers")

# ======================
# DIM_BIKESHOPS
# ======================
dim_bikeshops = bikeshops.select(
    "shop_id",
    "shop_name",
    "city",
    "state",
    "latitude",
    "longitude"
)

dim_bikeshops.write.mode("overwrite").parquet("../data/datamart/dim_bikeshops")

# ======================
# DIM_DATE
# ======================
dim_date = (
    orders.select("order_date").distinct()
    .withColumn("date_key", date_format("order_date", "yyyyMMdd").cast("int"))
    .withColumn("year", year("order_date"))
    .withColumn("month", month("order_date"))
    .withColumn("quarter", quarter("order_date"))
    .withColumn("weekday", dayofweek("order_date"))
)

dim_date.write.mode("overwrite").parquet("../data/datamart/dim_date")

spark.stop()

from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, count

spark = SparkSession.builder \
    .appName("AnalyticsVentesVelos") \
    .getOrCreate()

# ======================
# LOAD DATAMART TABLES
# ======================
fact_orders = spark.read.parquet("../data/datamart/fact_orders")
dim_bikes = spark.read.parquet("../data/datamart/dim_bikes")
dim_customers = spark.read.parquet("../data/datamart/dim_customers")
dim_bikeshops = spark.read.parquet("../data/datamart/dim_bikeshops")
dim_date = spark.read.parquet("../data/datamart/dim_date")


# ======================
# CREATE SQL VIEWS
# ======================
fact_orders.createOrReplaceTempView("fact_orders")
dim_bikes.createOrReplaceTempView("dim_bikes")
dim_customers.createOrReplaceTempView("dim_customers")
dim_bikeshops.createOrReplaceTempView("dim_bikeshops")
dim_date.createOrReplaceTempView("dim_date")

print("Vues SQL créées avec succès")

# ==========================================================
#  1 ANALYSE DES VENTES PAR PRODUIT
# ==========================================================
print("\n=== VENTES PAR PRODUIT / CATEGORIE ===")

spark.sql("""
SELECT
    b.model,
    b.category1,
    b.category2,
    SUM(f.quantity) AS total_quantity,
    SUM(f.total_amount) AS total_sales
FROM fact_orders f
JOIN dim_bikes b ON f.bike_id = b.bike_id
GROUP BY b.model, b.category1, b.category2
ORDER BY total_sales DESC
""").show(truncate=False)

# ==========================================================
#  2 ANALYSE PAR REGION
# ==========================================================

print("\n=== ANALYSE PAR REGION  ===")

spark.sql("""
SELECT
    s.state AS region,
    COUNT(DISTINCT f.order_id) AS nb_orders,
    SUM(f.total_amount) AS total_sales
FROM fact_orders f
CROSS JOIN dim_bikeshops s
GROUP BY s.state
ORDER BY total_sales DESC
""").show(truncate=False)

# ==========================================================
# 3️ ANALYSE DES VENTES PAR CLIENT
# ==========================================================
print("\n=== ANALYSE CLIENTS ===")

spark.sql("""
SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    COUNT(DISTINCT f.order_id) AS nb_orders,
    SUM(f.total_amount) AS total_spent,
    AVG(f.total_amount) AS avg_basket
FROM fact_orders f
JOIN dim_customers c ON f.customer_id = c.customer_id
GROUP BY c.customer_id, c.first_name, c.last_name
ORDER BY total_spent DESC
""").show(truncate=False)

# ==========================================================
# 4️ ANALYSE TEMPORELLE
# ==========================================================
print("\n=== ANALYSE TEMPORELLE (ANNEE / MOIS / TRIMESTRE) ===")

spark.sql("""
SELECT
    d.year,
    d.quarter,
    d.month,
    SUM(f.total_amount) AS total_sales
FROM fact_orders f
JOIN dim_date d
    ON f.order_date = d.order_date
GROUP BY d.year, d.quarter, d.month
ORDER BY d.year, d.month
""").show(truncate=False)

# ==========================================================
# 5️ IMPACT DES PROMOTIONS / REMISES
# (Simulation : remise si prix < 5000)
# ==========================================================
print("\n=== IMPACT DES REMISES ===")

spark.sql("""
SELECT
  CASE 
    WHEN f.price < 5000 THEN 'PROMO'
    ELSE 'NO_PROMO'
  END AS promo_flag,
  COUNT(*) AS nb_orders,
  SUM(f.total_amount) AS total_sales,
  AVG(f.total_amount) AS avg_order_value
FROM fact_orders f
GROUP BY
  CASE 
    WHEN f.price < 5000 THEN 'PROMO'
    ELSE 'NO_PROMO'
  END

""").show(truncate=False)

spark.stop()
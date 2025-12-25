from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("VSCodeTest").getOrCreate()
print("Spark fonctionne")
spark.stop()

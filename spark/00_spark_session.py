from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("TestSpark") \
    #.config("spark.metrics.conf", "spark/conf/metrics.properties")
    .config("spark.ui.prometheus.enabled", "true") \
    .config("spark.executor.processTreeMetrics.enabled", "true") \
    .getOrCreate()

print("Spark OK")
spark.stop()

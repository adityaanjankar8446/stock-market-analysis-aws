import sys
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from pyspark.sql.functions import col, to_date

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

# Read CSV from Bronze
df = spark.read.option("header", "true").csv("s3://stock-market-analysis-project1/bronze/batch/nifty50_1yr_prices.csv")

# Data Cleaning
df_clean = df.withColumn("date", to_date(col("date"))) \
    .withColumn("open", col("open").cast("double")) \
    .withColumn("high", col("high").cast("double")) \
    .withColumn("low", col("low").cast("double")) \
    .withColumn("close", col("close").cast("double")) \
    .withColumn("volume", col("volume").cast("long"))

# Write to Silver (Parquet)
df_clean.write.mode("overwrite").parquet("s3://stock-market-analysis-project1/silver/cleaned_batch_data/nifty50_prices/")
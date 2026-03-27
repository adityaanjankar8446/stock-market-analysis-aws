import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import col, to_date
from pyspark.sql.types import DoubleType, LongType
import re

# Glue job arguments
args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Read CSV from Bronze layer
df = spark.read.csv(
    "s3://stock-market-analysis-project1/bronze/batch/NIFTY 50-20-03-2025-to-20-03-2026.csv",
    header=True,
    inferSchema=True
)

# Strip extra spaces from column names
df = df.toDF(*[re.sub(r"\s+", " ", c).strip() for c in df.columns])

# Rename columns to simpler names
df = df.withColumnRenamed("Date", "trade_date") \
       .withColumnRenamed("Open", "open") \
       .withColumnRenamed("High", "high") \
       .withColumnRenamed("Low", "low") \
       .withColumnRenamed("Close", "close") \
       .withColumnRenamed("Shares Traded", "shares_traded") \
       .withColumnRenamed("Turnover (₹ Cr)", "turnover_cr")

# Convert data types
df = df.withColumn("trade_date", to_date(col("trade_date"), "dd-MMM-yyyy")) \
       .withColumn("open", col("open").cast(DoubleType())) \
       .withColumn("high", col("high").cast(DoubleType())) \
       .withColumn("low", col("low").cast(DoubleType())) \
       .withColumn("close", col("close").cast(DoubleType())) \
       .withColumn("shares_traded", col("shares_traded").cast(LongType())) \
       .withColumn("turnover_cr", col("turnover_cr").cast(DoubleType()))

# Drop rows with null values
df = df.dropna()

# Write to Silver layer in S3 (folders will be created automatically)
df.write.mode("overwrite").parquet("s3://stock-market-analysis-project1/silver/cleaned_batch_data/nifty_1year/")

print("Bronze → Silver ETL completed successfully!")

# Commit the Glue job
job.commit()






import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import col, to_date, year, month, dayofmonth

# ---------------------------
# GLUE JOB SETUP
# ---------------------------
args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# ---------------------------
# BRONZE PATH
# ---------------------------
bronze_path = "s3://stock-market-analysis-project1/bronze/streaming/"

# ---------------------------
# READ DATA
# ---------------------------
df_bronze = spark.read \
    .option("recursiveFileLookup", "true") \
    .json(bronze_path)

print("Bronze data loaded")

# ---------------------------
# CLEANING
# ---------------------------
df_clean = (
    df_bronze
    .withColumn("date", to_date(col("date"), "yyyy-MM-dd"))
    .withColumn("ingestion_time", col("ingestion_time").cast("timestamp"))

    .withColumnRenamed("open", "open_price")
    .withColumnRenamed("high", "high_price")
    .withColumnRenamed("low", "low_price")
    .withColumnRenamed("close", "close_price")
)

# ---------------------------
# REMOVE BAD RECORDS (CRITICAL FIX)
# ---------------------------
df_clean = df_clean.filter(col("date").isNotNull())

print("Null date records removed")

# ---------------------------
# CREATE PARTITIONS
# ---------------------------
df_clean = df_clean \
    .withColumn("year", year(col("date"))) \
    .withColumn("month", month(col("date"))) \
    .withColumn("day", dayofmonth(col("date")))

# ---------------------------
# REMOVE DUPLICATES
# ---------------------------
df_clean = df_clean.dropDuplicates(["symbol", "date"])

# ---------------------------
# FINAL SAFETY CHECK (NO NULL PARTITIONS)
# ---------------------------
df_clean = df_clean.filter(
    col("year").isNotNull() &
    col("month").isNotNull() &
    col("day").isNotNull()
)

print("Partition columns validated")

# ---------------------------
# SILVER PATH
# ---------------------------
silver_path = "s3://stock-market-analysis-project1/silver/cleaned_streaming_data/"

# ---------------------------
# WRITE DATA
# ---------------------------
df_clean.write \
    .mode("append") \
    .partitionBy("year", "month", "day") \
    .parquet(silver_path)

print("Data written to Silver successfully (NO DEFAULT PARTITIONS)")

job.commit()
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, explode, create_map, lit
from pyspark.sql.types import StringType
from itertools import chain

spark = SparkSession.builder.appName("FlattenStockData").getOrCreate()

bronze_path = "s3://stock-market-analysis-project1/bronze/streaming/"
silver_path = "s3://stock-market-analysis-project1/silver/cleaned_streaming_data/"

# Read JSON files recursively
df = spark.read.option("recursiveFileLookup", "true").json(bronze_path)

# Step 1: Get all timestamp field names dynamically from struct
time_series_cols = df.select("data.`Time Series (5min)`.*").columns

# Step 2: Convert struct fields into a map
# create_map requires (key1, value1, key2, value2, ...) format
# Flatten the column list into key-value pairs
map_cols = list(chain.from_iterable((lit(c), col(f"data.`Time Series (5min)`.`{c}`")) for c in time_series_cols))

df_map = df.withColumn("time_series_map", create_map(*map_cols))

# Step 3: Explode the map into rows
exploded_df = df_map.select(
    col("timestamp").alias("fetch_time"),
    col("data.`Meta Data`.`2. Symbol`").alias("symbol"),
    explode(col("time_series_map")).alias("trade_timestamp", "metrics")
)

# Step 4: Flatten metrics struct
final_df = exploded_df.select(
    "fetch_time",
    "symbol",
    "trade_timestamp",
    col("metrics.`1. open`").cast("double").alias("open"),
    col("metrics.`2. high`").cast("double").alias("high"),
    col("metrics.`3. low`").cast("double").alias("low"),
    col("metrics.`4. close`").cast("double").alias("close"),
    col("metrics.`5. volume`").cast("long").alias("volume")
)

# Step 5: Add trade_date partition
final_df = final_df.withColumn("trade_date", col("trade_timestamp").substr(1, 10))

# Step 6: Write to silver in Parquet
final_df.write.mode("overwrite").partitionBy("trade_date").parquet(silver_path)

print("Flattening and writing to silver layer completed successfully.")

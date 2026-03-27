from pyspark.context import SparkContext
from awsglue.context import GlueContext

sc = SparkContext.getOrCreate()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

df_meta = spark.read \
    .option("header", "true") \
    .csv("s3://stock-market-analysis-project1/bronze/batch/nifty50_metadata.csv")

df_meta.write \
    .mode("overwrite") \
    .parquet("s3://stock-market-analysis-project1/silver/cleaned_batch_data/nifty50_metadata/")
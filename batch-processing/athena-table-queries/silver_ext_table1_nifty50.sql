CREATE EXTERNAL TABLE batch_db.nifty50_metadata_silver (
    symbol STRING,
    company_name STRING,
    sector STRING
)
STORED AS PARQUET
LOCATION 's3://stock-market-analysis-project1/silver/cleaned_batch_data/nifty50_metadata/';
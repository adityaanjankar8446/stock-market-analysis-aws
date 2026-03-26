CREATE EXTERNAL TABLE IF NOT EXISTS streaming_db.streaming_data_silver_table
( symbol string, trade_timestamp string, close double, volume bigint, open double, high double, low double
)
STORED AS PARQUET
LOCATION 's3://stock-market-analysis-project1/silver/cleaned_streaming_data/'
TBLPROPERTIES ('parquet.compress'='SNAPPY')
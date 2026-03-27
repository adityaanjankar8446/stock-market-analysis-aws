CREATE EXTERNAL TABLE streaming_db.streaming_data_silver_table_new (
    symbol STRING,
    open_price DOUBLE,
    high_price DOUBLE,
    low_price DOUBLE,
    close_price DOUBLE,
    volume BIGINT,
    ingestion_time TIMESTAMP
)
PARTITIONED BY (year INT, month INT, day INT)
STORED AS PARQUET
LOCATION 's3://stock-market-analysis-project1/silver/cleaned_streaming_data/';
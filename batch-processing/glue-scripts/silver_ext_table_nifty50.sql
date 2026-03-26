CREATE EXTERNAL TABLE batch_db.nifty50_prices_silver (
    symbol STRING,
    date DATE,
    open DOUBLE,
    high DOUBLE,
    low DOUBLE,
    close DOUBLE,
    volume BIGINT
)
STORED AS PARQUET
LOCATION 's3://stock-market-analysis-project1/silver/cleaned_batch_data/new/cleaned_batch_data/';
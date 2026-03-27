CREATE TABLE IF NOT EXISTS streaming_db.daily_summary
WITH (
    format = 'PARQUET',
    external_location = 's3://stock-market-analysis-project1/gold/streaming/daily_summary/',
    partitioned_by = ARRAY['trade_date']
) AS
SELECT
    symbol,
    AVG(close) AS avg_close,
    MIN(close) AS min_close,
    MAX(close) AS max_close,
    SUM(volume) AS total_volume,
    date(from_iso8601_timestamp(regexp_replace(trade_timestamp, ' ', 'T'))) AS trade_date
FROM streaming_db.streaming_data_silver_table
GROUP BY
    symbol,
    date(from_iso8601_timestamp(regexp_replace(trade_timestamp, ' ', 'T')));
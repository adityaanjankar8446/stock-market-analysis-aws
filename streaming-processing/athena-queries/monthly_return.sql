CREATE TABLE IF NOT EXISTS streaming_db.monthly_summary
WITH (
    format = 'PARQUET',
    external_location = 's3://stock-market-analysis-project1/gold/streaming/monthly_summary/',
    partitioned_by = ARRAY['month']
) AS
SELECT
    symbol,
    AVG(close) AS avg_price,
    SUM(volume) AS total_volume,
    date_format(from_iso8601_timestamp(regexp_replace(trade_timestamp, ' ', 'T')), '%Y-%m') AS month
FROM streaming_db.streaming_data_silver_table
GROUP BY
    symbol,
    date_format(from_iso8601_timestamp(regexp_replace(trade_timestamp, ' ', 'T')), '%Y-%m');
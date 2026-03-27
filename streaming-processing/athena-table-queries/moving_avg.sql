CREATE TABLE IF NOT EXISTS streaming_db.moving_avg
WITH (
    format = 'PARQUET',
    external_location = 's3://stock-market-analysis-project1/gold/streaming/moving_avg/'
) AS
SELECT
    symbol,
    trade_timestamp,
    close,
    AVG(close) OVER (
        PARTITION BY symbol
        ORDER BY from_iso8601_timestamp(regexp_replace(trade_timestamp, ' ', 'T'))
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) AS moving_avg_7
FROM streaming_db.streaming_data_silver_table;
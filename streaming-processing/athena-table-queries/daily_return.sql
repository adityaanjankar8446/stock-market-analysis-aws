CREATE TABLE IF NOT EXISTS streaming_db.daily_returns
WITH (
    format = 'PARQUET',
    external_location = 's3://stock-market-analysis-project1/gold/streaming/daily_returns/'
) AS
SELECT
    symbol,
    trade_timestamp,
    close,
    LAG(close) OVER (
        PARTITION BY symbol
        ORDER BY from_iso8601_timestamp(regexp_replace(trade_timestamp, ' ', 'T'))
    ) AS prev_close,
    CASE
        WHEN LAG(close) OVER (
            PARTITION BY symbol
            ORDER BY from_iso8601_timestamp(regexp_replace(trade_timestamp, ' ', 'T'))
        ) IS NOT NULL THEN
            (close - LAG(close) OVER (
                PARTITION BY symbol
                ORDER BY from_iso8601_timestamp(regexp_replace(trade_timestamp, ' ', 'T'))
            )) / LAG(close) OVER (
                PARTITION BY symbol
                ORDER BY from_iso8601_timestamp(regexp_replace(trade_timestamp, ' ', 'T'))
            )
        ELSE NULL
    END AS daily_return
FROM streaming_db.streaming_data_silver_table;
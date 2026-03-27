CREATE TABLE daily_return_batch
WITH (
    format = 'PARQUET',
    external_location = 's3://stock-market-analysis-project1/gold/batch/daily_return/'
)
AS
SELECT 
    trade_date,
    close,
    LAG(close) OVER (ORDER BY trade_date) AS prev_close,
    (close - LAG(close) OVER (ORDER BY trade_date)) 
        / LAG(close) OVER (ORDER BY trade_date) AS daily_return
FROM batch_db.silver_batch_table;
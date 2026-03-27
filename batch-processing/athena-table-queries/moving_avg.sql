CREATE TABLE moving_avg_batch
WITH (
    format = 'PARQUET',
    external_location = 's3://stock-market-analysis-project1/gold/batch/moving_avg/'
)
AS
SELECT 
    trade_date,
    close,
    AVG(close) OVER (ORDER BY trade_date 
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) AS moving_avg_7
FROM batch_db.silver_batch_table;
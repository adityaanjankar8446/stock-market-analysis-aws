CREATE TABLE daily_summary_batch
WITH (
    format = 'PARQUET',
    external_location = 's3://stock-market-analysis-project1/gold/batch/daily_summary/'
)
AS
SELECT 
    trade_date,
    AVG(close) AS avg_close_price,
    MAX(high) AS highest_price,
    MIN(low) AS lowest_price,
    SUM(shares_traded) AS total_volume,
    SUM(turnover_cr) AS total_turnover
FROM batch_db.silver_batch_table
GROUP BY trade_date;
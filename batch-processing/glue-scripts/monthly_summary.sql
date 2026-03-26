CREATE TABLE monthly_summary_batch
WITH (
    format = 'PARQUET',
    external_location = 's3://stock-market-analysis-project1/gold/batch/monthly_summary/'
)
AS
SELECT 
    date_format(trade_date, '%Y-%m') AS month,
    AVG(close) AS avg_price,
    MAX(high) AS max_price,
    MIN(low) AS min_price,
    SUM(shares_traded) AS total_volume
FROM batch_db.silver_batch_table
GROUP BY date_format(trade_date, '%Y-%m');
CREATE TABLE batch_db.nifty50_gold
WITH (
    format = 'PARQUET',
    external_location = 's3://stock-market-analysis-project1/gold/batch/nifty50_gold/'
) AS
SELECT 
    p.symbol,
    m.company_name,
    m.sector,
    p.date,
    p.open,
    p.high,
    p.low,
    p.close,
    p.volume
FROM batch_db.nifty50_prices_silver p
JOIN batch_db.nifty50_metadata_silver m
ON upper(trim(p.symbol)) = upper(trim(m.symbol));
CREATE EXTERNAL TABLE batch_db.silver_batch_table 
( trade_date DATE, open DOUBLE, high DOUBLE, low DOUBLE, close DOUBLE, shares_traded BIGINT, turnover_cr DOUBLE ) 
STORED AS PARQUET 
LOCATION 's3://stock-market-analysis-project1/silver/cleaned_batch_data/nifty_1year/'
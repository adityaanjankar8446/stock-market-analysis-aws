import boto3
import requests
import json
from datetime import datetime
import time

# ---------------------------
# CONFIGURATION
# ---------------------------
KINESIS_STREAM_NAME = "stock-stream"  # must match your Kinesis stream
API_URL = "https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol=IBM&interval=5min&apikey=demo"
NUM_RECORDS = 10         # number of records to send
SLEEP_INTERVAL = 60      # seconds between API calls

# ---------------------------
# CREATE KINESIS CLIENT
# ---------------------------
kinesis = boto3.client('kinesis', region_name='ap-south-1')

# ---------------------------
# FUNCTION TO FETCH AND SEND DATA
# ---------------------------
def fetch_and_stream():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()  # raise error for bad status
        data = response.json()

        record = {
            "timestamp": str(datetime.now()),
            "data": data
        }

        kinesis.put_record(
            StreamName=KINESIS_STREAM_NAME,
            Data=json.dumps(record),
            PartitionKey="stock"
        )

        print(" Data sent:", record["timestamp"])

    except requests.exceptions.RequestException as e:
        print("❌ Request error:", e)
    except Exception as e:
        print("❌ Error:", e)

# ---------------------------
# MAIN LOOP
# ---------------------------
if __name__ == "__main__":
    try:
        for i in range(NUM_RECORDS):
            fetch_and_stream()
            if i < NUM_RECORDS - 1:   # skip sleep after last record
                time.sleep(SLEEP_INTERVAL)
        print("Streaming completed. Sent", NUM_RECORDS, "records.")

    except KeyboardInterrupt:
        print(" Streaming manually stopped by user.")
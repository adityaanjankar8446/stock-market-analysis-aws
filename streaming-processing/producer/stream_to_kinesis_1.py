import boto3
import requests
import json
from datetime import datetime
import time
import signal

# ---------------------------
# CONFIGURATION
# ---------------------------
KINESIS_STREAM_NAME = "stock-stream1"
REGION = "ap-south-1"

API_KEY = "809Z1MRA7P3CER1X"

API_URL = "https://www.alphavantage.co/query"
API_PARAMS = {
    "function": "TIME_SERIES_DAILY",
    "symbol": "IBM",
    "apikey": API_KEY
}

# Run once every 24 hours
SLEEP_INTERVAL = 86400   # 24 * 60 * 60
# SLEEP_INTERVAL = 3600      #1 hour
# ---------------------------
# GLOBAL VARIABLES
# ---------------------------
running = True
last_sent_date = None

# ---------------------------
# STOP HANDLER
# ---------------------------
def stop_stream(signum, frame):
    global running
    print("\n⏹️ Stopping streaming...")
    running = False

signal.signal(signal.SIGINT, stop_stream)

# ---------------------------
# AWS CLIENT
# ---------------------------
kinesis = boto3.client("kinesis", region_name=REGION)

# ---------------------------
# FETCH + STREAM DAILY DATA
# ---------------------------
def fetch_and_stream():
    global last_sent_date

    try:
        response = requests.get(API_URL, params=API_PARAMS, timeout=10)
        response.raise_for_status()
        data = response.json()

        time_series = data.get("Time Series (Daily)", {})

        if not time_series:
            print("⚠️ No daily data received")
            return

        # Get latest available date
        latest_date = sorted(time_series.keys())[-1]

        # Avoid duplicate send
        if latest_date == last_sent_date:
            print(f"ℹ️ Already sent data for {latest_date}")
            return

        values = time_series[latest_date]

        record = {
            "date": latest_date,
            "ingestion_time": datetime.utcnow().isoformat(),
            "symbol": "IBM",
            "open": float(values["1. open"]),
            "high": float(values["2. high"]),
            "low": float(values["3. low"]),
            "close": float(values["4. close"]),
            "volume": int(values["5. volume"])
        }

        # Send to Kinesis
        kinesis.put_record(
            StreamName=KINESIS_STREAM_NAME,
            Data=json.dumps(record),
            PartitionKey="IBM"
        )

        last_sent_date = latest_date

        print(f"✅ Daily data streamed for {latest_date}")

    except Exception as e:
        print("❌ Error:", e)

# ---------------------------
# MAIN LOOP
# ---------------------------
def start_stream():
    print("🚀 Daily streaming started... Press Ctrl+C to stop\n")

    while running:
        fetch_and_stream()
        print("⏳ Waiting for next day...")
        time.sleep(SLEEP_INTERVAL)

    print("✅ Streaming stopped.")

# ---------------------------
# ENTRY POINT
# ---------------------------
if __name__ == "__main__":
    start_stream()
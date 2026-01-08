import pandas as pd
import numpy as np
from database import get_connection

def run_analytics():
    """
    Loads click data and prints basic statistics.
    """
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM clicks", conn)
    conn.close()

    if df.empty:
        print("No click data available.")
        return

    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["date"] = df["timestamp"].dt.date

    daily_clicks = df.groupby("date").size()

    print("Average clicks per day:", np.mean(daily_clicks))
    print("Maximum clicks per day:", np.max(daily_clicks))
    print("Standard deviation:", np.std(daily_clicks))

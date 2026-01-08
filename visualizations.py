import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
from database import get_connection

def show_static_plot():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM clicks", conn)
    conn.close()

    if df.empty:
        print("No data to plot")
        return

    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["date"] = df["timestamp"].dt.date

    daily = df.groupby("date").size()

    plt.figure()
    daily.plot(kind="bar")
    plt.title("Clicks Per Day")
    plt.xlabel("Date")
    plt.ylabel("Number of Clicks")
    plt.show()

def show_interactive_plot():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM clicks", conn)
    conn.close()

    if df.empty:
        print("No data to plot")
        return

    fig = px.histogram(df, x="short_code", title="Clicks Per Short URL")
    fig.show()

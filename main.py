import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# -----------------------------
# SETTINGS
# -----------------------------
ticker = "AAPL"
start_date = "2023-01-01"
end_date = "2025-01-01"

# -----------------------------
# FETCH STOCK DATA
# -----------------------------
print("Downloading stock data...")

df = yf.download(ticker, start=start_date, end=end_date)

# CSV FALLBACK
if df.empty:
    print("API failed. Loading CSV file...")
    df = pd.read_csv("data/sample_stock_data.csv")

# -----------------------------
# DATA CLEANING
# -----------------------------
print("Cleaning data...")

df.dropna(inplace=True)

# -----------------------------
# DAILY RETURNS
# -----------------------------
df["Daily Return"] = df["Close"].pct_change()

# -----------------------------
# MOVING AVERAGES
# -----------------------------
df["MA_20"] = df["Close"].rolling(window=20).mean()
df["MA_50"] = df["Close"].rolling(window=50).mean()

# -----------------------------
# VOLATILITY
# -----------------------------
volatility = df["Daily Return"].std()

# -----------------------------
# HIGHEST & LOWEST PRICE
# -----------------------------
highest_price = df["High"].max()
lowest_price = df["Low"].min()

# -----------------------------
# SAVE CLEAN DATA
# -----------------------------
df.to_csv("outputs/clean_stock_data.csv")

# -----------------------------
# VISUALIZATION
# -----------------------------

# Closing Price Chart
plt.figure(figsize=(12,6))
plt.plot(df["Close"], label="Close Price")
plt.title(f"{ticker} Closing Price")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.savefig("images/closing_price_chart.png")
plt.close()

# Moving Average Chart
plt.figure(figsize=(12,6))
plt.plot(df["Close"], label="Close Price")
plt.plot(df["MA_20"], label="20-Day MA")
plt.plot(df["MA_50"], label="50-Day MA")
plt.title(f"{ticker} Moving Averages")
plt.legend()
plt.savefig("images/moving_average_chart.png")
plt.close()

# Daily Returns Distribution
plt.figure(figsize=(10,5))
sns.histplot(df["Daily Return"].dropna(), bins=50)
plt.title("Daily Returns Distribution")
plt.savefig("images/daily_returns_distribution.png")
plt.close()

# -----------------------------
# FINAL REPORT
# -----------------------------
report = f"""
STOCK MARKET ANALYSIS REPORT
============================

Ticker: {ticker}

Highest Price: {highest_price}
Lowest Price: {lowest_price}

Volatility: {volatility}

Average Daily Return:
{df['Daily Return'].mean()}

Analysis Completed Successfully.
"""

with open("reports/final_report.txt", "w") as file:
    file.write(report)

print(report)

print("Charts saved in images folder.")
print("Report saved in reports folder.")
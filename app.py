import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt

st.title("Stock Market Data Analyzer")

ticker = st.text_input("Enter Stock Ticker", "AAPL")

df = yf.download(ticker, period="1y")

st.write(df.tail())

fig, ax = plt.subplots(figsize=(10,5))
ax.plot(df["Close"])

st.pyplot(fig)
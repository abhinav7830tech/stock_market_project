import streamlit as st
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

st.title("📈 AI Stock Market Dashboard")

ticker = st.text_input("Enter Stock Symbol", "GOOGL")

data = yf.download(ticker, start="2020-01-01", end="2024-01-01")

data['MA50'] = data['Close'].rolling(50).mean()
data['MA200'] = data['Close'].rolling(200).mean()

st.subheader("Stock Data")
st.write(data.tail())

fig, ax = plt.subplots()

ax.plot(data['Close'], label="Close Price")
ax.plot(data['MA50'], label="MA50")
ax.plot(data['MA200'], label="MA200")

ax.legend()

st.pyplot(fig)
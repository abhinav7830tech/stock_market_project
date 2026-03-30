import matplotlib
matplotlib.use("TkAgg")

import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
data = yf.download("AAPL", start="2020-01-01", end="2024-01-01")

data['MA50'] = data['Close'].rolling(50).mean()
data['MA200'] = data['Close'].rolling(200).mean()

plt.figure(figsize=(12,6))

plt.plot(data['Close'], label="Close Price")
plt.plot(data['MA50'], label="MA50")
plt.plot(data['MA200'], label="MA200")

plt.title("Apple Stock with Moving Averages")
plt.xlabel("Date")
plt.ylabel("Price")

plt.legend()
plt.show()
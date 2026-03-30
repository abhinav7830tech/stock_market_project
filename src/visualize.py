import yfinance as yf
import matplotlib.pyplot as plt

data = yf.download("AAPL", start="2020-01-01", end="2024-01-01")

plt.figure(figsize=(12,6))
plt.plot(data['Close'], label="Close Price")
plt.title("Apple Stock Price")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.show()
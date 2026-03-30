import yfinance as yf
import pandas as pd

def load_stock_data(ticker, start, end):
    data = yf.download(ticker, start=start, end=end)
    return data

if __name__ == "__main__":
    stock = load_stock_data("AAPL", "2020-01-01", "2024-01-01")
    print(stock.head())
import yfinance as yf
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

data = yf.download("AAPL", start="2020-01-01", end="2024-01-01")

data['Target'] = data['Close'].shift(-1)

data = data.dropna()

X = data[['Open','High','Low','Volume']]
y = data['Target']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)

model = LinearRegression()
model.fit(X_train, y_train)

prediction = model.predict(X_test)

print("Next day prediction:", prediction[:5])
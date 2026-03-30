# Stock Market Analysis & Prediction Project

A Python project for stock market data analysis, visualization, and prediction using machine learning.

## Features

- **Data Loading**: Fetch stock data using Yahoo Finance (yfinance)
- **Technical Indicators**: Calculate moving averages (MA50, MA200)
- **Visualization**: Plot stock prices and technical indicators
- **Prediction**: Linear regression model for next-day stock price prediction
- **Dashboard**: Interactive Streamlit web dashboard

## Project Structure

```
stock_market_project/
├── main.py                 # Main entry point
├── requirements.txt       # Python dependencies
├── src/
│   ├── data_loader.py     # Stock data loading utilities
│   ├── prediction.py      # ML-based stock prediction
│   ├── indicators.py     # Technical indicators calculation
│   └── visualize.py      # Stock price visualization
└── dashboard/
    └── app.py            # Streamlit dashboard
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Data Loader
```bash
python src/data_loader.py
```

### Visualization
```bash
python src/visualize.py
python src/indicators.py
```

### Prediction Model
```bash
python src/prediction.py
```

### Dashboard
```bash
streamlit run dashboard/app.py
```

## Dependencies

- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- yfinance
- jupyterlab
- streamlit (for dashboard)

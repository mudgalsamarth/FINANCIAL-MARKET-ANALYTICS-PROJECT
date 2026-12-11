# Bharat MarketScope
### Indian Financial Market Analytics Platform

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://financial-market-analytics-projectgit-tqpwhww55x8hdzdhrljdku.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Status](https://img.shields.io/badge/Status-Deployed-success)](https://financial-market-analytics-projectgit-tqpwhww55x8hdzdhrljdku.streamlit.app/)

## Live Application

**Try Bharat MarketScope:**  
https://financial-market-analytics-projectgit-tqpwhww55x8hdzdhrljdku.streamlit.app/

Bharat MarketScope is an interactive financial market analytics platform built with Python and Streamlit. It helps users explore Indian equity markets through historical stock data, technical indicators, statistical analysis, and interactive visualizations.

The application supports Nifty 50 stocks, selected Indian market indices, custom ticker symbols, and user-uploaded OHLCV datasets.

## Key Features

### 1. Indian Market Data Analysis
- Nifty 50 stock universe.
- Selected Indian market indices.
- Custom stock ticker selection.
- Historical market data retrieval using Yahoo Finance via `yfinance`.

### 2. Interactive Price Analysis
- Candlestick charts.
- Trading volume visualization.
- Historical price exploration.
- Simple Moving Averages (SMA 20, SMA 50, SMA 200).

### 3. Technical Indicators
- Relative Strength Index (RSI 14).
- Moving Average Convergence Divergence (MACD).
- MACD signal line and histogram.
- Rolling volatility analysis.

### 4. Financial Analytics
- Latest closing price.
- Daily percentage change.
- 20-session volatility.
- Maximum drawdown.
- Stock performance comparison.

### 5. Data Import and Export
- Upload custom stock ticker CSV files.
- Upload historical OHLCV datasets.
- Download analyzed OHLCV data.
- Export summary financial metrics as CSV files.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Streamlit | Interactive web application |
| Plotly | Interactive financial visualizations |
| yfinance | Historical market data retrieval |

## Application Sections

| Section | Functionality |
|---|---|
| Price & Volume | Candlestick charts, volume and moving averages |
| Technical Indicators | RSI, MACD and volatility |
| Market Comparison | Relative performance comparison |
| Data & Export | Historical data and downloadable CSV reports |

## Project Structure

```text
FINANCIAL-MARKET-ANALYTICS-PROJECT/
│
├── app.py
├── requirements.txt
├── README.md
├── DEPLOYMENT.md
│
└── src/
    ├── __init__.py
    ├── analysis.py
    ├── data.py
    └── india_universe.py
```

## Installation and Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/mudgalsamarth/FINANCIAL-MARKET-ANALYTICS-PROJECT.git
```

### 2. Enter the project directory

```bash
cd FINANCIAL-MARKET-ANALYTICS-PROJECT
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open locally in your browser.

## Sample Custom Symbol CSV

The application accepts a CSV containing a `symbol` or `ticker` column.

Example:

| symbol |
|---|
| RELIANCE.NS |
| TCS.NS |
| INFY.NS |
| HDFCBANK.NS |
| ICICIBANK.NS |





## Data Source and Limitations

- Historical market data is retrieved using Yahoo Finance through the unofficial `yfinance` Python library.
- Data availability, accuracy, and coverage depend on the external data provider.
- The application does not guarantee real-time quotes or complete NSE/BSE instrument coverage.
- Large data requests may take longer or encounter provider rate limits.

## Future Improvements

- Portfolio performance tracking.
- Advanced statistical analysis.
- Machine learning-based market trend research.
- Risk and return comparison.
- Additional market indices and asset classes.
- Automated financial reporting.

## Disclaimer

This project is developed for educational, analytical, and portfolio demonstration purposes only. It does not provide investment recommendations or financial advice. Market data may be delayed, incomplete, or inaccurate.

## Author

**Developed as a Financial Data Analytics project using Python.**

GitHub Repository:  
https://github.com/mudgalsamarth/FINANCIAL-MARKET-ANALYTICS-PROJECT

Live Demo:  
https://financial-market-analytics-projectgit-tqpwhww55x8hdzdhrljdku.streamlit.app/

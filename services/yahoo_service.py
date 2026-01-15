import yfinance as yf

def fetch_stock(ticker):
    data = yf.download(ticker, period="1d", interval="1d")

    if data.empty:
        return None

    row = data.iloc[-1]

    return {
        "ticker": ticker,
        "open": float(row["Open"]),
        "high": float(row["High"]),
        "low": float(row["Low"]),
        "close": float(row["Close"]),
        "volume": int(row["Volume"]),
        "date": str(data.index[-1].date())
    }

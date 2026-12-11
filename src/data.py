import pandas as pd
import yfinance as yf

COLS = ["Date","Open","High","Low","Close","Volume"]

def normalize_ohlcv(frame):
    df = frame.copy()
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = [c[0] if isinstance(c, tuple) else c for c in df.columns]
    df.columns = [str(c).strip() for c in df.columns]
    if "Date" not in df.columns:
        if "Datetime" in df.columns: df = df.rename(columns={"Datetime":"Date"})
        elif isinstance(df.index, pd.DatetimeIndex): df = df.reset_index().rename(columns={"index":"Date"})
        else: raise ValueError("Data must include a Date or Datetime column.")
    ren = {c:c.title() for c in df.columns if c.lower() in ["open","high","low","close","volume"]}
    df = df.rename(columns=ren)
    missing = [c for c in COLS if c not in df.columns]
    if missing: raise ValueError("Missing CSV columns: " + ", ".join(missing))
    df = df[COLS].copy()
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce", utc=True).dt.tz_convert(None)
    for c in COLS[1:]: df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna(subset=["Date","Close"])
    df = df[df.Close > 0].drop_duplicates("Date").sort_values("Date").reset_index(drop=True)
    if df.empty: raise ValueError("No valid market rows found.")
    return df

def fetch_market_data(symbol, period="1y", interval="1d"):
    frame = yf.download(symbol, period=period, interval=interval, auto_adjust=True, progress=False, threads=False)
    if frame is None or frame.empty:
        raise ValueError("No data returned. Check symbol, period or provider availability.")
    return normalize_ohlcv(frame.reset_index())

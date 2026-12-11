import numpy as np
import pandas as pd
import plotly.graph_objects as go

def add_indicators(frame):
    df = frame.copy().sort_values("Date").reset_index(drop=True)
    close = df.Close.astype(float)
    df["Daily_Return_Pct"] = close.pct_change() * 100
    for n in (20,50,200):
        df[f"SMA_{n}"] = close.rolling(n).mean()
    df["EMA_12"] = close.ewm(span=12, adjust=False).mean()
    df["EMA_26"] = close.ewm(span=26, adjust=False).mean()
    df["MACD"] = df.EMA_12 - df.EMA_26
    df["MACD_signal"] = df.MACD.ewm(span=9, adjust=False).mean()
    df["MACD_hist"] = df.MACD - df.MACD_signal
    delta = close.diff()
    gain, loss = delta.clip(lower=0), -delta.clip(upper=0)
    ag = gain.ewm(alpha=1/14, min_periods=14, adjust=False).mean()
    al = loss.ewm(alpha=1/14, min_periods=14, adjust=False).mean()
    rs = ag / al.replace(0, np.nan)
    df["RSI_14"] = (100 - 100/(1+rs)).mask((al==0)&(ag>0),100).mask((ag==0)&(al>0),0)
    df["Volatility_20d"] = close.pct_change().rolling(20).std() * np.sqrt(252) * 100
    df["Drawdown_Pct"] = (close / close.cummax() - 1) * 100
    return df

def summary(df):
    last = df.iloc[-1]
    def val(x): return float(x) if pd.notna(x) else np.nan
    return {
        "latest_date": str(pd.to_datetime(last.Date).date()),
        "latest_close": val(last.Close),
        "daily_return": val(last.Daily_Return_Pct),
        "rsi": val(last.RSI_14),
        "volatility": val(last.Volatility_20d),
        "max_drawdown": val(df.Drawdown_Pct.min()),
        "period_return": val((df.Close.iloc[-1]/df.Close.iloc[0]-1)*100),
        "observations": int(len(df))
    }

def comparison_chart(data):
    fig = go.Figure()
    for symbol, df in data.items():
        if not df.empty:
            fig.add_trace(go.Scatter(x=df.Date, y=df.Close/df.Close.iloc[0]*100, mode="lines", name=symbol))
    fig.update_layout(title="Relative performance (start = 100)", yaxis_title="Indexed price", height=450, hovermode="x unified")
    return fig

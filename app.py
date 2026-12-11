import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from src.data import fetch_market_data, normalize_ohlcv
from src.analysis import add_indicators, summary, comparison_chart
from src.india_universe import NIFTY_50, INDIAN_INDICES

st.set_page_config(page_title="Bharat MarketScope", page_icon="📈", layout="wide")
st.title("Bharat MarketScope")
st.caption("Indian equity and index analytics | Historical data | Technical indicators | Educational use")

with st.sidebar:
    st.header("Market universe")
    universe = st.selectbox("Choose universe", ["Nifty 50", "Indian indices", "Custom symbols", "Upload symbol CSV", "Upload OHLCV data"])
    if universe == "Nifty 50":
        symbols = NIFTY_50
    elif universe == "Indian indices":
        symbols = list(INDIAN_INDICES.values())
    elif universe == "Custom symbols":
        raw = st.text_area("Yahoo Finance symbols", "RELIANCE.NS, TCS.NS, INFY.NS, ^NSEI, ^BSESN")
        symbols = [x.strip().upper() for x in raw.split(",") if x.strip()]
    elif universe == "Upload symbol CSV":
        symbol_file = st.file_uploader("CSV with a symbol or ticker column", type=["csv"])
        symbols = []
        if symbol_file:
            sf = pd.read_csv(symbol_file)
            col = next((c for c in sf.columns if c.lower().strip() in ("symbol", "ticker")), None)
            if col:
                symbols = sorted(set(sf[col].dropna().astype(str).str.strip().str.upper()))
            else:
                st.error("CSV must have a 'symbol' or 'ticker' column.")
    else:
        uploaded_data = st.file_uploader("OHLCV CSV", type=["csv"])
        symbols = []

    period = st.selectbox("Historical period", ["1mo", "3mo", "6mo", "1y", "2y", "5y"], index=3)
    interval = st.selectbox("Interval", ["1d", "1wk", "1mo"])
    run = st.button("Load market data", type="primary", use_container_width=True)

if "market" not in st.session_state:
    st.session_state.market = {}

if run:
    loaded = {}
    if universe == "Upload OHLCV data":
        if uploaded_data is None:
            st.error("Upload an OHLCV CSV first.")
        else:
            try:
                raw_df = normalize_ohlcv(pd.read_csv(uploaded_data))
                loaded[uploaded_data.name.rsplit(".", 1)[0].upper()] = add_indicators(raw_df)
            except Exception as e:
                st.error(str(e))
    else:
        if not symbols:
            st.warning("Select or enter at least one symbol.")
        else:
            if len(symbols) > 25:
                st.warning("Large downloads may take time or be rate-limited. Try a smaller batch if requests fail.")
            progress = st.progress(0)
            for i, symbol in enumerate(symbols):
                try:
                    loaded[symbol] = add_indicators(fetch_market_data(symbol, period, interval))
                except Exception as e:
                    st.warning(f"{symbol}: {e}")
                progress.progress((i + 1) / len(symbols))
    if loaded:
        st.session_state.market = loaded
        st.success(f"Loaded {len(loaded)} instrument(s).")

market = st.session_state.market
if not market:
    st.info("Choose Nifty 50, Indian indices, enter symbols, or upload your own data, then click Load market data.")
    st.markdown("""
    **Starter universe**
    - Nifty 50 constituent symbols
    - Common index tickers: Nifty 50, Bank Nifty, Sensex, Nifty IT, Nifty Next 50
    - Custom CSV symbol universe
    - User-provided OHLCV CSV
    """)
    st.stop()

symbol = st.selectbox("Instrument", list(market.keys()))
df = market[symbol]
m = summary(df)

a,b,c,d,e = st.columns(5)
a.metric("Latest close", f"{m['latest_close']:,.2f}")
b.metric("Daily change", f"{m['daily_return']:.2f}%" if pd.notna(m["daily_return"]) else "N/A")
c.metric("RSI 14", f"{m['rsi']:.1f}" if pd.notna(m["rsi"]) else "N/A")
d.metric("20-session volatility", f"{m['volatility']:.2f}%" if pd.notna(m["volatility"]) else "N/A")
e.metric("Max drawdown", f"{m['max_drawdown']:.2f}%")

t1,t2,t3,t4 = st.tabs(["Price & volume", "Technical indicators", "Market comparison", "Data & export"])
with t1:
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(go.Candlestick(x=df.Date, open=df.Open, high=df.High, low=df.Low, close=df.Close, name="OHLC"), secondary_y=False)
    for col in ("SMA_20", "SMA_50", "SMA_200"):
        fig.add_trace(go.Scatter(x=df.Date, y=df[col], name=col), secondary_y=False)
    fig.add_trace(go.Bar(x=df.Date, y=df.Volume, name="Volume", opacity=.2), secondary_y=True)
    fig.update_layout(height=570, xaxis_rangeslider_visible=False, hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)
with t2:
    x,y = st.columns(2)
    with x:
        f = go.Figure(go.Scatter(x=df.Date, y=df.RSI_14, name="RSI 14"))
        f.add_hline(y=70, line_dash="dash"); f.add_hline(y=30, line_dash="dash")
        f.update_layout(title="Relative Strength Index", yaxis_range=[0,100], height=350)
        st.plotly_chart(f, use_container_width=True)
    with y:
        f = go.Figure()
        f.add_trace(go.Scatter(x=df.Date, y=df.MACD, name="MACD"))
        f.add_trace(go.Scatter(x=df.Date, y=df.MACD_signal, name="Signal"))
        f.add_trace(go.Bar(x=df.Date, y=df.MACD_hist, name="Histogram", opacity=.3))
        f.update_layout(title="MACD", height=350)
        st.plotly_chart(f, use_container_width=True)
    st.line_chart(df.set_index("Date")[["Volatility_20d"]])
with t3:
    if len(market) < 2:
        st.info("Load at least two instruments to compare relative performance.")
    else:
        st.plotly_chart(comparison_chart(market), use_container_width=True)
        rows = []
        for name, frame in market.items():
            row = summary(frame); row["symbol"] = name; rows.append(row)
        st.dataframe(pd.DataFrame(rows).set_index("symbol"), use_container_width=True)
with t4:
    st.dataframe(df.tail(100), use_container_width=True)
    st.download_button("Download analyzed OHLCV CSV", df.to_csv(index=False).encode(), f"{symbol}_analysis.csv", "text/csv")
    st.download_button("Download summary metrics CSV", pd.DataFrame([m]).to_csv(index=False).encode(), f"{symbol}_metrics.csv", "text/csv")

st.caption("Data source: Yahoo Finance via yfinance for prototype use. It is unofficial and does not guarantee full exchange coverage or real-time quotes. Not investment advice.")

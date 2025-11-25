import yfinance as yf
import mplfinance as mpf
import pandas as pd
ticker = input("Enter the stock name: ").upper()
try:
    df = yf.download(
        ticker,
        start="2025-01-01",
        end="2025-10-24",
        auto_adjust=False
    )
except Exception as e:
    print("Error fetching data. Possible invalid ticker.")
    print("Details:", e)
    exit()
if df.empty:
    print("❌ No data found. This ticker may be invalid or Yahoo Finance returned 404.")
else:
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df = df[['Open', 'High', 'Low', 'Close', 'Volume']]

    mpf.plot(
        df,
        type='candle',
        style='charles',
        title=f'{ticker} Candlestick Chart',
        ylabel='Price'
    )

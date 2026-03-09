from __future__ import annotations

import os
from typing import Union

import pandas as pd
import yfinance as yf


def get_stock_data(ticker: str, start_date: Union[str, "pd.Timestamp"], end_date: Union[str, "pd.Timestamp"]) -> pd.DataFrame:
    """
    Download daily OHLCV data for a ticker between start_date (inclusive) and end_date (exclusive).
    Returns a pandas DataFrame indexed by date with columns: Open, High, Low, Close, Volume.
    """
    if not ticker or not str(ticker).strip():
        raise ValueError("ticker must be a non-empty string")

    start_ts = pd.to_datetime(start_date)
    end_ts = pd.to_datetime(end_date)
    if pd.isna(start_ts) or pd.isna(end_ts):
        raise ValueError("start_date and end_date must be valid dates")
    if start_ts >= end_ts:
        raise ValueError("start_date must be earlier than end_date")

    df = yf.download(
        tickers=str(ticker).strip().upper(),
        start=start_ts.strftime("%Y-%m-%d"),
        end=end_ts.strftime("%Y-%m-%d"),
        interval="1d",
        auto_adjust=False,
        actions=False,
        progress=False,
        threads=True,
    )

    if df is None or df.empty:
        raise RuntimeError(f"No data returned for ticker={ticker} in range {start_ts.date()} to {end_ts.date()}")

    # yfinance returns capitalized OHLCV columns (and often "Adj Close"); keep strict OHLCV.
    expected = ["Open", "High", "Low", "Close", "Volume"]
    missing = [c for c in expected if c not in df.columns]
    if missing:
        raise RuntimeError(f"Missing expected columns from yfinance response: {missing}. Got columns: {list(df.columns)}")

    df = df[expected].copy()
    df.index.name = "Date"
    return df


if __name__ == "__main__":
    ticker = "AAPL"
    start_date = "2015-01-01"
    end_date = "2024-01-01"

    data = get_stock_data(ticker, start_date, end_date)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = script_dir  # this file lives in the data/ folder
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, f"{ticker}_{start_date}_to_{end_date}.csv")
    data.to_csv(out_path)

    print(f"Saved CSV to: {out_path}")
    print(data.head(5))

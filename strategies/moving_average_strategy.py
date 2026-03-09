from __future__ import annotations

import pandas as pd


def generate_signals(data: pd.DataFrame, short_window: int = 20, long_window: int = 50) -> pd.DataFrame:
    if not isinstance(data, pd.DataFrame):
        raise TypeError("data must be a pandas DataFrame")
    if "Close" not in data.columns:
        raise ValueError("data must contain a 'Close' column")
    if not isinstance(short_window, int) or not isinstance(long_window, int):
        raise TypeError("short_window and long_window must be integers")
    if short_window <= 0 or long_window <= 0:
        raise ValueError("short_window and long_window must be > 0")
    if short_window >= long_window:
        raise ValueError("short_window must be < long_window")

    close = data["Close"].astype(float)

    short_ma = close.rolling(window=short_window, min_periods=1).mean()
    long_ma = close.rolling(window=long_window, min_periods=1).mean()

    signal = (short_ma > long_ma).astype(int)
    positions = signal.diff().fillna(0).astype(int)

    out = pd.DataFrame(
        {
            "price": close,
            "short_ma": short_ma,
            "long_ma": long_ma,
            "signal": signal,
            "positions": positions,
        },
        index=data.index,
    )
    out.index.name = data.index.name
    return out

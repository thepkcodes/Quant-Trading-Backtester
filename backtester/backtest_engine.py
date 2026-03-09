from __future__ import annotations

import pandas as pd


def run_backtest(data: pd.DataFrame, signals: pd.DataFrame, initial_capital: float = 10000) -> pd.DataFrame:
    if not isinstance(data, pd.DataFrame) or not isinstance(signals, pd.DataFrame):
        raise TypeError("data and signals must be pandas DataFrames")
    if "Close" not in data.columns:
        raise ValueError("data must contain a 'Close' column")
    if "signal" not in signals.columns:
        raise ValueError("signals must contain a 'signal' column")
    if initial_capital <= 0:
        raise ValueError("initial_capital must be > 0")

    price = data["Close"].astype(float)

    signal = signals["signal"].reindex(price.index).ffill().fillna(0).astype(int)
    signal = signal.clip(lower=0, upper=1)

    shares_per_trade = 100
    shares_held = signal * shares_per_trade
    trades = shares_held.diff().fillna(shares_held).astype(int)  # +100 buy, -100 sell, 0 hold

    cash = (initial_capital - (trades * price).cumsum()).astype(float)
    holdings = (shares_held * price).astype(float)
    total = (cash + holdings).astype(float)
    daily_returns = total.pct_change().fillna(0.0)

    out = pd.DataFrame(
        {
            "holdings": holdings,
            "cash": cash,
            "total portfolio value": total,
            "daily returns": daily_returns,
        },
        index=price.index,
    )
    out.index.name = data.index.name
    return out

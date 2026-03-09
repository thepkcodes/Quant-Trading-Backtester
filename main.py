from __future__ import annotations

import os
from pathlib import Path

import pandas as pd

from backtester.backtest_engine import run_backtest
from metrics.performance_metrics import max_drawdown, sharpe_ratio, total_return
from results.plot_results import plot_trading_results
from strategies.moving_average_strategy import generate_signals


def _project_root() -> Path:
    return Path(__file__).resolve().parent


def _default_csv_path() -> Path:
    data_dir = _project_root() / "data"
    candidates = sorted([p for p in data_dir.glob("*.csv") if p.is_file()])
    if not candidates:
        raise FileNotFoundError(f"No CSV files found in {data_dir}")

    # Prefer AAPL file if present, else first CSV
    for p in candidates:
        if p.name.upper().startswith("AAPL_"):
            return p
    return candidates[0]


def load_price_data(csv_path: os.PathLike | str) -> pd.DataFrame:
    df = pd.read_csv(csv_path, parse_dates=["Date"])
    df = df.set_index("Date").sort_index()
    return df


if __name__ == "__main__":
    csv_path = _default_csv_path()
    print(f"Loading data from: {csv_path}")

    data = load_price_data(csv_path)

    signals = generate_signals(data, short_window=20, long_window=50)
    portfolio = run_backtest(data, signals, initial_capital=10000)

    sr = sharpe_ratio(portfolio["daily returns"])
    mdd = max_drawdown(portfolio["total portfolio value"])
    tr = total_return(float(portfolio["total portfolio value"].iloc[0]), float(portfolio["total portfolio value"].iloc[-1]))

    print("\nPerformance Metrics")
    print(f"Sharpe Ratio (annualized, 252d): {sr:.4f}")
    print(f"Max Drawdown: {mdd:.2%}")
    print(f"Total Return: {tr:.2%}")

    out_img = plot_trading_results(
        data=data,
        signals=signals,
        portfolio=portfolio,
        filename="trading_results.png",
        title=f"Backtest: {csv_path.stem}",
    )
    print(f"\nSaved plot to: {out_img}")

from __future__ import annotations

import os
from typing import Optional

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd


def plot_trading_results(
    data: pd.DataFrame,
    signals: pd.DataFrame,
    portfolio: pd.DataFrame,
    *,
    output_dir: Optional[str] = None,
    filename: str = "trading_results.png",
    title: str = "Trading Results",
) -> str:
    """
    Creates a two-panel plot:
    - Stock price with buy/sell markers
    - Portfolio value over time

    Saves the plot to the results folder and returns the saved file path.
    """
    if not isinstance(data, pd.DataFrame) or not isinstance(signals, pd.DataFrame) or not isinstance(portfolio, pd.DataFrame):
        raise TypeError("data, signals, and portfolio must be pandas DataFrames")
    if "Close" not in data.columns:
        raise ValueError("data must contain a 'Close' column")
    if "positions" not in signals.columns:
        raise ValueError("signals must contain a 'positions' column (trade changes)")
    if "total portfolio value" not in portfolio.columns:
        raise ValueError("portfolio must contain a 'total portfolio value' column")

    idx = data.index
    if not isinstance(idx, pd.DatetimeIndex):
        idx = pd.to_datetime(idx)

    price = data["Close"].reindex(idx).astype(float)
    positions = signals["positions"].reindex(idx).fillna(0).astype(int)
    total_value = portfolio["total portfolio value"].reindex(idx).astype(float)

    buy_idx = positions[positions > 0].index
    sell_idx = positions[positions < 0].index

    fig, (ax_price, ax_port) = plt.subplots(2, 1, figsize=(12, 8), sharex=True, constrained_layout=True)
    fig.suptitle(title)

    ax_price.plot(idx, price, label="Close", linewidth=1.2, color="black")
    if len(buy_idx) > 0:
        ax_price.scatter(buy_idx, price.reindex(buy_idx), marker="^", s=60, color="green", label="Buy")
    if len(sell_idx) > 0:
        ax_price.scatter(sell_idx, price.reindex(sell_idx), marker="v", s=60, color="red", label="Sell")
    ax_price.set_ylabel("Price")
    ax_price.grid(True, alpha=0.25)
    ax_price.legend(loc="best")

    ax_port.plot(idx, total_value, label="Total Portfolio Value", linewidth=1.4, color="tab:blue")
    ax_port.set_ylabel("Portfolio Value")
    ax_port.grid(True, alpha=0.25)
    ax_port.legend(loc="best")

    ax_port.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax_port.xaxis.set_major_formatter(mdates.ConciseDateFormatter(ax_port.xaxis.get_major_locator()))

    if output_dir is None:
        output_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(output_dir, exist_ok=True)

    out_path = os.path.join(output_dir, filename)
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


if __name__ == "__main__":
    print(
        "This module provides plot_trading_results(data, signals, portfolio).\n"
        "Example usage:\n"
        "  out = plot_trading_results(data, signals, portfolio)\n"
        "  print('Saved:', out)"
    )

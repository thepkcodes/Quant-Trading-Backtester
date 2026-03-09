from __future__ import annotations

import math
from typing import Iterable, Union

import numpy as np
import pandas as pd


def sharpe_ratio(returns: Union[pd.Series, np.ndarray, Iterable[float]]) -> float:
    """
    Annualized Sharpe ratio assuming daily returns and 252 trading days.
    Risk-free rate is assumed to be 0 (i.e., returns are excess returns).
    """
    r = pd.Series(returns, dtype="float64").dropna()
    if r.size < 2:
        return 0.0

    mean = float(r.mean())
    std = float(r.std(ddof=1))
    if std == 0.0 or math.isclose(std, 0.0):
        return 0.0

    return float(math.sqrt(252.0) * (mean / std))


def max_drawdown(portfolio_values: Union[pd.Series, np.ndarray, Iterable[float]]) -> float:
    """
    Maximum drawdown as a positive fraction (e.g., 0.25 for -25%).
    """
    v = pd.Series(portfolio_values, dtype="float64").dropna()
    if v.empty:
        return 0.0

    running_max = v.cummax()
    drawdown = (v / running_max) - 1.0
    mdd = float(drawdown.min())  # most negative
    if not np.isfinite(mdd):
        return 0.0
    return float(-mdd)


def total_return(initial_value: float, final_value: float) -> float:
    if initial_value == 0:
        raise ValueError("initial_value must be non-zero")
    return float((final_value / initial_value) - 1.0)

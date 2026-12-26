"""Optional risk indicators (bonus)."""

import math

import pandas as pd

TRADING_DAYS = 252


def annualized_volatility(returns: pd.DataFrame) -> dict[str, float]:
    """Annualized volatility in %, from daily returns in %: std * sqrt(252)."""
    if len(returns) < 2:
        raise ValueError("at least two daily returns are needed")
    std = returns.std(ddof=1)
    return {
        ticker: float(std[ticker] * math.sqrt(TRADING_DAYS))
        for ticker in returns.columns
    }


def max_drawdown(base: pd.DataFrame) -> dict[str, float]:
    """Maximum drawdown in % (negative or zero), from a base-100 or price table.

    For each date: level / running maximum - 1. The worst value is kept.
    """
    if base.empty:
        raise ValueError("cannot compute a drawdown on an empty table")
    drawdown = base / base.cummax() - 1
    return {ticker: float(drawdown[ticker].min() * 100) for ticker in base.columns}


def correlation(
    returns: pd.DataFrame, first: str = "MSFT", second: str = "LLY"
) -> float:
    """Pearson correlation of the daily returns of two tickers."""
    if len(returns) < 2:
        raise ValueError("at least two daily returns are needed")
    return float(returns[first].corr(returns[second]))

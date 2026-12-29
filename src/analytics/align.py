"""Alignment of the price series on their common dates."""

import pandas as pd


def align(prices: pd.DataFrame) -> pd.DataFrame:
    """Turn the long price table (contract 1) into a wide table on common dates.

    Input: one row per (date, ticker) with columns ``date``, ``ticker``, ``close``.
    Output: index ``date``, one column per ticker, only the dates where every
    ticker has a close, sorted by date.
    """
    if prices.empty:
        raise ValueError("cannot align an empty price table")

    wide = prices.pivot(index="date", columns="ticker", values="close")
    wide = wide.dropna(how="any").sort_index()
    wide.columns.name = None

    if wide.empty:
        raise ValueError("the series have no common date")
    return wide


def dropped_dates(prices: pd.DataFrame, wide: pd.DataFrame) -> dict[str, int]:
    """Number of dates removed by the alignment, for each ticker."""
    counts = prices.groupby("ticker")["date"].nunique()
    return {ticker: int(counts[ticker] - len(wide)) for ticker in counts.index}

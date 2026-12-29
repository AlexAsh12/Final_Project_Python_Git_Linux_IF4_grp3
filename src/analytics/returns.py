"""Daily and total returns, in percent."""

import pandas as pd


def daily_returns(wide: pd.DataFrame) -> pd.DataFrame:
    """Daily arithmetic returns in %: (C_t / C_{t-1} - 1) * 100. The first date is dropped."""
    return (wide / wide.shift(1) - 1).iloc[1:] * 100


def total_return(wide: pd.DataFrame) -> dict[str, float]:
    """Total return over the window in %, for each ticker: (C_end / C_start - 1) * 100."""
    if wide.empty:
        raise ValueError("cannot compute a return on an empty table")
    first, last = wide.iloc[0], wide.iloc[-1]
    if (first == 0).any():
        raise ValueError("a series starts at 0: return is undefined")
    return {
        ticker: float((last[ticker] / first[ticker] - 1) * 100)
        for ticker in wide.columns
    }

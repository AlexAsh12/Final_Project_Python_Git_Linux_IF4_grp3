"""Base-100 normalisation."""

import pandas as pd


def base_100(wide: pd.DataFrame) -> pd.DataFrame:
    """Normalise every column so that its first value is 100: C_t / C_start * 100."""
    if wide.empty:
        raise ValueError("cannot normalise an empty table")
    first = wide.iloc[0]
    if (first == 0).any():
        raise ValueError("a series starts at 0: base 100 is undefined")
    return wide / first * 100

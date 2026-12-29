"""Single analytics result consumed by the dashboard (contract 2)."""

import pandas as pd

from src.analytics.align import align, dropped_dates
from src.analytics.base100 import base_100
from src.analytics.compare import relative_performance
from src.analytics.returns import daily_returns, total_return


def build_snapshot(
    prices: pd.DataFrame,
    benchmark: str = "SP500",
    instruments: tuple[str, str] = ("MSFT", "LLY"),
) -> dict:
    """Align the three series, compute every indicator and return one dict for the app."""
    tickers = [benchmark, *instruments]
    missing = sorted(set(tickers) - set(prices["ticker"]))
    if missing:
        raise ValueError(f"missing series: {', '.join(missing)}")

    selected = prices[prices["ticker"].isin(tickers)]
    wide = align(selected)[tickers]

    totals = total_return(wide)
    relative = relative_performance(totals, benchmark)
    dropped = dropped_dates(selected, wide)
    warnings = [
        f"{ticker}: {count} date(s) removed during alignment"
        for ticker, count in dropped.items()
        if count > 0
    ]
    source = (
        str(selected["source"].iloc[0]) if "source" in selected.columns else "unknown"
    )

    return {
        "benchmark": benchmark,
        "instruments": list(instruments),
        "source": source,
        "start": wide.index[0].strftime("%Y-%m-%d"),
        "end": wide.index[-1].strftime("%Y-%m-%d"),
        "frequency": "daily",
        "n_common_dates": len(wide),
        "dropped_dates": {ticker: dropped[ticker] for ticker in tickers},
        "base_100": base_100(wide),
        "daily_returns": daily_returns(wide),
        "kpi": {
            ticker: {
                "total_return_pct": totals[ticker],
                "relative_vs_benchmark_pp": relative[ticker],
            }
            for ticker in tickers
        },
        "warnings": warnings,
    }

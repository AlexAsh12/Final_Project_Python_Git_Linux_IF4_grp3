"""Comparison of each instrument with the benchmark."""


def relative_performance(
    total_returns: dict[str, float], benchmark: str = "SP500"
) -> dict[str, float]:
    """Out/under-performance versus the benchmark, in percentage points.

    R_instrument - R_benchmark for every ticker (0.0 for the benchmark itself).
    """
    if benchmark not in total_returns:
        raise ValueError(f"benchmark {benchmark!r} is missing from the returns")
    reference = total_returns[benchmark]
    return {ticker: value - reference for ticker, value in total_returns.items()}

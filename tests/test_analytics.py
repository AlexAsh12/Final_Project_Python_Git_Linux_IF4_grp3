import pandas as pd
import pytest

from src.analytics.align import align, dropped_dates
from src.analytics.base100 import base_100
from src.analytics.returns import daily_returns, total_return


@pytest.fixture
def prices():
    """Three tickers over three dates; LLY has no close on 2026-01-05."""
    rows = [
        ("2026-01-02", "SP500", 100.0),
        ("2026-01-02", "MSFT", 50.0),
        ("2026-01-02", "LLY", 200.0),
        ("2026-01-05", "SP500", 102.0),
        ("2026-01-05", "MSFT", 55.0),
        ("2026-01-06", "SP500", 101.0),
        ("2026-01-06", "MSFT", 60.0),
        ("2026-01-06", "LLY", 190.0),
    ]
    df = pd.DataFrame(rows, columns=["date", "ticker", "close"])
    df["date"] = pd.to_datetime(df["date"])
    return df


def test_align_keeps_only_common_dates(prices):
    wide = align(prices)
    assert list(wide.index) == list(pd.to_datetime(["2026-01-02", "2026-01-06"]))
    assert sorted(wide.columns) == ["LLY", "MSFT", "SP500"]


def test_dropped_dates_counts_removed_dates(prices):
    wide = align(prices)
    assert dropped_dates(prices, wide) == {"LLY": 0, "MSFT": 1, "SP500": 1}


def test_base_100_starts_at_100(prices):
    result = base_100(align(prices))
    assert (result.iloc[0] == 100).all()


def test_base_100_known_value(prices):
    result = base_100(align(prices))
    assert result["MSFT"].iloc[-1] == pytest.approx(120.0)
    assert result["LLY"].iloc[-1] == pytest.approx(95.0)


def test_total_return_known_values(prices):
    result = total_return(align(prices))
    assert result["MSFT"] == pytest.approx(20.0)
    assert result["LLY"] == pytest.approx(-5.0)
    assert result["SP500"] == pytest.approx(1.0)


def test_daily_returns_drops_first_date(prices):
    result = daily_returns(align(prices))
    assert len(result) == 1
    assert result["MSFT"].iloc[0] == pytest.approx(20.0)


def test_align_empty_table_raises():
    with pytest.raises(ValueError):
        align(pd.DataFrame(columns=["date", "ticker", "close"]))

import pandas as pd
import pytest

from src.analytics.compare import relative_performance
from src.analytics.snapshot import build_snapshot

EXPECTED_KEYS = {
    "benchmark",
    "instruments",
    "source",
    "start",
    "end",
    "frequency",
    "n_common_dates",
    "dropped_dates",
    "base_100",
    "daily_returns",
    "kpi",
    "warnings",
}


@pytest.fixture
def prices():
    """SP500, MSFT and LLY over three dates; LLY has no close on 2026-01-05."""
    rows = [
        ("2026-01-02", "SP500", 100.0),
        ("2026-01-02", "MSFT", 50.0),
        ("2026-01-02", "LLY", 200.0),
        ("2026-01-05", "SP500", 102.0),
        ("2026-01-05", "MSFT", 55.0),
        ("2026-01-06", "SP500", 110.0),
        ("2026-01-06", "MSFT", 60.0),
        ("2026-01-06", "LLY", 190.0),
    ]
    df = pd.DataFrame(rows, columns=["date", "ticker", "close"])
    df["date"] = pd.to_datetime(df["date"])
    df["source"] = "sample"
    return df


def test_relative_performance_in_points():
    result = relative_performance({"SP500": 10.0, "MSFT": 20.0, "LLY": -5.0})
    assert result == {"SP500": 0.0, "MSFT": 10.0, "LLY": -15.0}


def test_relative_performance_missing_benchmark_raises():
    with pytest.raises(ValueError):
        relative_performance({"MSFT": 20.0})


def test_snapshot_has_contract_keys(prices):
    assert set(build_snapshot(prices)) == EXPECTED_KEYS


def test_snapshot_kpi_known_values(prices):
    kpi = build_snapshot(prices)["kpi"]
    assert kpi["SP500"]["total_return_pct"] == pytest.approx(10.0)
    assert kpi["SP500"]["relative_vs_benchmark_pp"] == pytest.approx(0.0)
    assert kpi["MSFT"]["relative_vs_benchmark_pp"] == pytest.approx(10.0)
    assert kpi["LLY"]["relative_vs_benchmark_pp"] == pytest.approx(-15.0)


def test_snapshot_base_100_starts_at_100(prices):
    base = build_snapshot(prices)["base_100"]
    assert list(base.columns) == ["SP500", "MSFT", "LLY"]
    assert (base.iloc[0] == 100).all()


def test_snapshot_reports_dropped_dates(prices):
    snapshot = build_snapshot(prices)
    assert snapshot["n_common_dates"] == 2
    assert snapshot["dropped_dates"] == {"SP500": 1, "MSFT": 1, "LLY": 0}
    assert snapshot["warnings"] == [
        "MSFT: 1 date(s) removed during alignment",
        "SP500: 1 date(s) removed during alignment",
    ]
    assert snapshot["source"] == "sample"


def test_snapshot_missing_series_raises(prices):
    with pytest.raises(ValueError):
        build_snapshot(prices[prices["ticker"] != "LLY"])

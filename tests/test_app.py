import pandas as pd
import pytest

from src.app.dashboard import create_app
from src.app.figures import build_comparison_figure
from src.app.layout import build_layout, build_source_badge


@pytest.fixture
def sample_snapshot() -> dict:
    dates = pd.to_datetime(["2026-01-02", "2026-01-05", "2026-01-06"])
    base_100 = pd.DataFrame(
        {
            "SP500": [100.0, 101.0, 102.0],
            "MSFT": [100.0, 102.0, 105.0],
            "LLY": [100.0, 99.0, 101.0],
        },
        index=dates,
    )
    daily_returns = pd.DataFrame(
        {
            "SP500": [1.0, 0.99],
            "MSFT": [2.0, 2.94],
            "LLY": [-1.0, 2.02],
        },
        index=dates[1:],
    )
    return {
        "benchmark": "SP500",
        "instruments": ["MSFT", "LLY"],
        "source": "sample",
        "start": "2026-01-02",
        "end": "2026-01-06",
        "frequency": "daily",
        "n_common_dates": 3,
        "dropped_dates": {"SP500": 0, "MSFT": 1, "LLY": 0},
        "base_100": base_100,
        "daily_returns": daily_returns,
        "kpi": {
            "SP500": {"total_return_pct": 2.0, "relative_vs_benchmark_pp": 0.0},
            "MSFT": {"total_return_pct": 5.0, "relative_vs_benchmark_pp": 3.0},
            "LLY": {"total_return_pct": 1.0, "relative_vs_benchmark_pp": -1.0},
        },
        "warnings": ["MSFT: 1 date(s) removed during alignment"],
    }


def test_comparison_figure_base100_has_three_traces(sample_snapshot: dict) -> None:
    fig = build_comparison_figure(sample_snapshot, metric="base_100")
    assert len(fig.data) == 3
    names = " ".join(trace.name for trace in fig.data)
    assert "SP500" in names
    assert "MSFT" in names
    assert "LLY" in names
    assert "SAMPLE" in fig.layout.title.text


def test_comparison_figure_daily_returns(sample_snapshot: dict) -> None:
    fig = build_comparison_figure(sample_snapshot, metric="daily_returns")
    assert len(fig.data) == 3
    assert "Daily return" in fig.layout.yaxis.title.text


def test_comparison_figure_handles_missing_snapshot() -> None:
    fig = build_comparison_figure(None)
    assert len(fig.data) == 0
    assert "unavailable" in fig.layout.annotations[0].text.lower()


def test_source_badge_never_shows_sample_as_live() -> None:
    sample_badge = build_source_badge("sample")
    yahoo_badge = build_source_badge("yahoo")
    assert "not live" in sample_badge.children.lower()
    assert "live" in yahoo_badge.children.lower()


def test_layout_displays_kpis_warnings_and_controls(sample_snapshot: dict) -> None:
    layout = build_layout(sample_snapshot)
    text = str(layout)
    assert "SP500" in text
    assert "MSFT" in text
    assert "LLY" in text
    assert "+3.00 pp vs SP500" in text
    assert "-1.00 pp vs SP500" in text
    assert "metric-selector" in text
    assert "MSFT: 1 date(s) removed during alignment" in text


def test_layout_error_state_when_snapshot_missing() -> None:
    layout = build_layout(None, error_message="Yahoo unreachable")
    text = str(layout)
    assert "Data unavailable" in text
    assert "Yahoo unreachable" in text


def test_create_app_registers_callback(sample_snapshot: dict) -> None:
    app = create_app(snapshot=sample_snapshot)
    assert app.layout is not None
    assert len(app.callback_map) == 1

import logging
import os
from datetime import date, timedelta
from typing import Any

from dash import Dash

from src.app.callbacks import register_callbacks
from src.app.layout import build_layout

log = logging.getLogger(__name__)

DEFAULT_BENCHMARK = "SP500"
DEFAULT_INSTRUMENTS = ("MSFT", "LLY")


def load_default_snapshot(
    source: str | None = None,
) -> tuple[dict[str, Any] | None, str | None]:
    selected_source = (source or os.environ.get("MARKETPULSE_SOURCE", "yahoo")).lower()
    end_date = date.today()
    start_date = end_date - timedelta(days=365)
    tickers = [DEFAULT_BENCHMARK, *DEFAULT_INSTRUMENTS]

    try:
        from src.analytics.snapshot import build_snapshot
        from src.data.loader import load_prices
    except ImportError as exc:
        log.warning("Required modules unavailable: %s", exc)
        return None, f"Data or analytics module is not installed yet ({exc})."

    try:
        prices = load_prices(
            tickers=tickers,
            start=start_date.isoformat(),
            end=end_date.isoformat(),
            source=selected_source,
        )
        snapshot = build_snapshot(
            prices=prices,
            benchmark=DEFAULT_BENCHMARK,
            instruments=DEFAULT_INSTRUMENTS,
        )
        return snapshot, None
    except Exception as exc:
        log.warning("Failed to build snapshot (source=%s): %s", selected_source, exc)
        return None, f"Unable to load market data (source={selected_source}): {exc}"


def create_app(
    snapshot: dict[str, Any] | None = None,
    error_message: str | None = None,
) -> Dash:
    app = Dash(__name__, title="MarketPulse Dashboard")
    app.layout = build_layout(snapshot=snapshot, error_message=error_message)
    if snapshot and not error_message:
        register_callbacks(app, snapshot)
    return app


def _build_default_app() -> Dash:
    snapshot, error = load_default_snapshot()
    return create_app(snapshot=snapshot, error_message=error)


app = _build_default_app()
server = app.server


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8050"))
    app.run(host=host, port=port, debug=False)

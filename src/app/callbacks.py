from typing import Any

from dash import Dash, Input, Output

from src.app.figures import build_comparison_figure


def register_callbacks(app: Dash, snapshot: dict[str, Any] | None) -> None:
    @app.callback(
        Output("comparison-chart", "figure"),
        Input("metric-selector", "value"),
    )
    def update_comparison_chart(metric: str) -> Any:
        return build_comparison_figure(snapshot, metric=metric)

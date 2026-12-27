from typing import Any

import plotly.graph_objects as go

TICKER_LABELS: dict[str, str] = {
    "SP500": "S&P 500 (SP500)",
    "MSFT": "Microsoft Corp. (MSFT)",
    "LLY": "Eli Lilly and Co. (LLY)",
}

TICKER_COLORS: dict[str, str] = {
    "SP500": "#4b5563",
    "MSFT": "#2563eb",
    "LLY": "#059669",
}


def build_empty_figure(message: str = "No market data available.") -> go.Figure:
    fig = go.Figure()
    fig.add_annotation(
        text=message,
        xref="paper",
        yref="paper",
        x=0.5,
        y=0.5,
        showarrow=False,
        font={"size": 15, "color": "#6b7280"},
    )
    fig.update_layout(
        template="plotly_white",
        xaxis={"visible": False},
        yaxis={"visible": False},
        height=420,
        margin={"l": 40, "r": 30, "t": 50, "b": 40},
    )
    return fig


def build_comparison_figure(
    snapshot: dict[str, Any] | None,
    metric: str = "base_100",
) -> go.Figure:
    if not snapshot:
        return build_empty_figure("Data unavailable: snapshot is empty.")

    if metric not in ("base_100", "daily_returns"):
        return build_empty_figure(f"Unsupported metric: {metric!r}.")

    df = snapshot.get(metric)
    if df is None or df.empty:
        return build_empty_figure(f"No data available for metric {metric!r}.")

    benchmark = snapshot.get("benchmark", "SP500")
    instruments = snapshot.get("instruments", [])
    ordered_tickers = [t for t in [benchmark, *instruments] if t in df.columns]
    if not ordered_tickers:
        ordered_tickers = list(df.columns)

    is_base_100 = metric == "base_100"
    title = (
        "Relative performance — Base 100"
        if is_base_100
        else "Daily returns (%)"
    )
    y_title = "Index (base 100 = start date)" if is_base_100 else "Daily return (%)"
    hover_unit = " pts" if is_base_100 else " %"

    fig = go.Figure()
    for ticker in ordered_tickers:
        label = TICKER_LABELS.get(ticker, ticker)
        color = TICKER_COLORS.get(ticker)
        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=df[ticker],
                mode="lines",
                name=label,
                line={"color": color, "width": 2.2 if ticker != benchmark else 1.8},
                hovertemplate=(
                    f"<b>{label}</b><br>%{{x|%Y-%m-%d}}<br>"
                    f"%{{y:.2f}}{hover_unit}<extra></extra>"
                ),
            )
        )

    baseline = 100.0 if is_base_100 else 0.0
    fig.add_hline(y=baseline, line_dash="dot", line_color="#9ca3af", line_width=1)

    source = str(snapshot.get("source", "unknown")).upper()
    start = snapshot.get("start", "?")
    end = snapshot.get("end", "?")
    frequency = snapshot.get("frequency", "daily")

    fig.update_layout(
        title=f"{title}  ({start} → {end} | {frequency} | source: {source})",
        template="plotly_white",
        height=460,
        hovermode="x unified",
        xaxis_title="Date",
        yaxis_title=y_title,
        legend={"orientation": "h", "yanchor": "bottom", "y": 1.02, "x": 0},
        margin={"l": 60, "r": 30, "t": 80, "b": 50},
    )
    return fig

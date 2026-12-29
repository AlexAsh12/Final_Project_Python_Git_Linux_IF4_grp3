from typing import Any

from dash import dcc, html

from src.app.figures import TICKER_LABELS, build_comparison_figure

SOURCE_LABELS: dict[str, tuple[str, str, str]] = {
    "yahoo": ("LIVE — Yahoo Finance", "#065f46", "#d1fae5"),
    "sample": ("OFFLINE — Sample CSV (not live)", "#92400e", "#fef3c7"),
}


def build_source_badge(source: str) -> html.Span:
    key = source.lower()
    label, fg, bg = SOURCE_LABELS.get(
        key, (f"Source: {source.upper()}", "#374151", "#e5e7eb")
    )
    return html.Span(
        label,
        id="source-badge",
        style={
            "display": "inline-block",
            "padding": "4px 10px",
            "borderRadius": "999px",
            "fontSize": "12px",
            "fontWeight": "600",
            "color": fg,
            "backgroundColor": bg,
        },
    )


def build_kpi_cards(snapshot: dict[str, Any] | None) -> html.Div:
    if not snapshot or not snapshot.get("kpi"):
        return html.Div(
            "KPIs unavailable: no snapshot loaded.",
            id="kpi-container",
            style={"color": "#6b7280", "padding": "12px 0"},
        )

    benchmark = snapshot.get("benchmark", "SP500")
    instruments = snapshot.get("instruments", [])
    kpis = snapshot["kpi"]
    ordered_tickers = [t for t in [benchmark, *instruments] if t in kpis]

    cards = []
    for ticker in ordered_tickers:
        entry = kpis[ticker]
        total_ret = float(entry.get("total_return_pct", 0.0))
        rel_pp = float(entry.get("relative_vs_benchmark_pp", 0.0))
        label = TICKER_LABELS.get(ticker, ticker)
        rel_text = (
            "Benchmark reference (0.00 pp)"
            if ticker == benchmark
            else f"{rel_pp:+.2f} pp vs {benchmark}"
        )
        rel_color = (
            "#4b5563"
            if ticker == benchmark
            else ("#059669" if rel_pp >= 0 else "#dc2626")
        )

        cards.append(
            html.Div(
                [
                    html.Div(
                        label,
                        style={
                            "fontSize": "13px",
                            "color": "#4b5563",
                            "marginBottom": "6px",
                        },
                    ),
                    html.Div(
                        f"{total_ret:+.2f} %",
                        style={
                            "fontSize": "26px",
                            "fontWeight": "700",
                            "color": "#111827",
                        },
                    ),
                    html.Div(
                        rel_text,
                        style={
                            "fontSize": "13px",
                            "fontWeight": "600",
                            "color": rel_color,
                        },
                    ),
                ],
                style={
                    "flex": "1",
                    "minWidth": "220px",
                    "padding": "16px 18px",
                    "borderRadius": "10px",
                    "border": "1px solid #e5e7eb",
                    "backgroundColor": "#ffffff",
                },
            )
        )

    return html.Div(
        cards,
        id="kpi-container",
        style={
            "display": "flex",
            "flexWrap": "wrap",
            "gap": "14px",
            "marginBottom": "18px",
        },
    )


def build_warnings_banner(warnings: list[str] | None) -> html.Div:
    if not warnings:
        return html.Div(id="warnings-banner")

    return html.Div(
        [
            html.Strong("Data notes: "),
            html.Span(" | ".join(warnings)),
        ],
        id="warnings-banner",
        style={
            "padding": "10px 14px",
            "borderRadius": "8px",
            "border": "1px solid #fcd34d",
            "backgroundColor": "#fffbeb",
            "color": "#92400e",
            "fontSize": "13px",
            "marginBottom": "16px",
        },
    )


def build_error_state(message: str) -> html.Div:
    return html.Div(
        [
            html.H2("MarketPulse — Data unavailable", style={"color": "#991b1b"}),
            html.P(message, id="error-message", style={"color": "#374151"}),
            html.P(
                "Check your network connection or switch to offline sample data "
                "(source='sample').",
                style={"color": "#6b7280", "fontSize": "14px"},
            ),
        ],
        id="error-banner",
        style={
            "maxWidth": "720px",
            "margin": "48px auto",
            "padding": "24px",
            "borderRadius": "10px",
            "border": "1px solid #fecaca",
            "backgroundColor": "#fef2f2",
            "fontFamily": "system-ui, -apple-system, sans-serif",
        },
    )


def build_layout(
    snapshot: dict[str, Any] | None,
    error_message: str | None = None,
) -> html.Div:
    if error_message or not snapshot:
        return build_error_state(
            error_message or "No snapshot was provided to the dashboard."
        )

    source = str(snapshot.get("source", "unknown"))
    start = snapshot.get("start", "?")
    end = snapshot.get("end", "?")
    frequency = snapshot.get("frequency", "daily")
    n_dates = snapshot.get("n_common_dates", "?")
    warnings = snapshot.get("warnings", [])

    return html.Div(
        [
            html.Div(
                [
                    html.Div(
                        [
                            html.H1(
                                "MarketPulse — US Equities vs S&P 500",
                                style={"margin": "0 0 6px 0", "fontSize": "26px"},
                            ),
                            html.P(
                                f"Period: {start} → {end} · Frequency: {frequency} "
                                f"· Common dates: {n_dates} · Adjusted close",
                                id="metadata-line",
                                style={
                                    "margin": 0,
                                    "color": "#4b5563",
                                    "fontSize": "14px",
                                },
                            ),
                        ]
                    ),
                    build_source_badge(source),
                ],
                style={
                    "display": "flex",
                    "justifyContent": "space-between",
                    "alignItems": "flex-start",
                    "flexWrap": "wrap",
                    "gap": "12px",
                    "marginBottom": "18px",
                },
            ),
            build_warnings_banner(warnings),
            build_kpi_cards(snapshot),
            html.Div(
                [
                    html.Label(
                        "Displayed series:",
                        htmlFor="metric-selector",
                        style={"fontWeight": "600", "marginRight": "10px"},
                    ),
                    dcc.RadioItems(
                        id="metric-selector",
                        options=[
                            {"label": "Base 100 (cumulative)", "value": "base_100"},
                            {"label": "Daily returns (%)", "value": "daily_returns"},
                        ],
                        value="base_100",
                        inline=True,
                        inputStyle={"marginRight": "6px"},
                        labelStyle={"marginRight": "18px"},
                    ),
                ],
                style={
                    "display": "flex",
                    "alignItems": "center",
                    "flexWrap": "wrap",
                    "marginBottom": "10px",
                    "fontSize": "14px",
                },
            ),
            dcc.Graph(
                id="comparison-chart",
                figure=build_comparison_figure(snapshot, metric="base_100"),
                config={"displayModeBar": True},
            ),
            html.Footer(
                "Units: Base 100 index (first common date = 100), total return in %, "
                "benchmark spread in percentage points (pp). "
                "No financial calculation is performed in the dashboard layer.",
                style={"marginTop": "14px", "fontSize": "12px", "color": "#6b7280"},
            ),
        ],
        style={
            "maxWidth": "1100px",
            "margin": "0 auto",
            "padding": "24px",
            "backgroundColor": "#f9fafb",
            "minHeight": "100vh",
            "fontFamily": "system-ui, -apple-system, sans-serif",
            "color": "#111827",
        },
    )

import plotly.graph_objects as go
from dash import dcc, html

from risk import build_risk_snapshot


def format_metric(value, unit=""):
    """Format a risk indicator for display."""

    if value is None:
        return "N/A"

    return f"{value:.2f}{unit}"


def make_risk_card(ticker, metrics, colors, assets):
    """Display the risk indicators of one instrument."""

    return html.Div(
        [
            html.H3(
                ticker,
                style={"color": assets[ticker]},
            ),
            html.P("Volatilité annualisée"),
            html.H2(format_metric(metrics["annualized_volatility"], "%")),
            html.P("Sharpe Ratio"),
            html.H2(format_metric(metrics["sharpe_ratio"])),
            html.P("Maximum Drawdown"),
            html.H2(
                format_metric(metrics["max_drawdown"], "%"),
                style={"color": colors["red"]},
            ),
        ],
        style={
            "backgroundColor": colors["background"],
            "color": colors["ivory"],
            "padding": "20px",
            "borderRadius": "12px",
            "border": "1px solid #66583D",
            "flex": "1",
            "minWidth": "180px",
        },
    )


def make_risk_chart(risk, key, title, y_title, assets, chart_layout):
    """Create an interactive risk chart for the three instruments."""

    figure = go.Figure()
    missing = []

    for ticker, color in assets.items():
        series = risk[ticker][key]

        if not series:
            missing.append(ticker)
            continue

        figure.add_trace(
            go.Scatter(
                x=[row["date"] for row in series],
                y=[row["value"] for row in series],
                mode="lines",
                name=ticker,
                line={"color": color, "width": 2.5},
            )
        )

    figure.update_layout(**chart_layout(title, y_title))

    if missing:
        figure.add_annotation(
            text="Données insuffisantes : " + ", ".join(missing),
            x=0.5,
            y=0.9,
            xref="paper",
            yref="paper",
            showarrow=False,
        )

    return figure


def build_risk_panel(snapshot, colors, assets, chart_layout):
    """Build the risk section from the existing market snapshot."""

    risk = build_risk_snapshot(snapshot)

    cards = [make_risk_card(ticker, risk[ticker], colors, assets) for ticker in assets]

    drawdown_chart = make_risk_chart(
        risk,
        "drawdown",
        "Maximum Drawdown — Evolution",
        "Drawdown (%)",
        assets,
        chart_layout,
    )

    volatility_chart = make_risk_chart(
        risk,
        "rolling_volatility",
        "Volatilité glissante — 30 observations",
        "Volatilité annualisée (%)",
        assets,
        chart_layout,
    )

    return html.Div(
        [
            html.Div(
                cards,
                style={
                    "display": "flex",
                    "gap": "18px",
                    "flexWrap": "wrap",
                },
            ),
            dcc.Graph(figure=drawdown_chart),
            dcc.Graph(figure=volatility_chart),
            html.P(
                "Hypothèses : 252 jours de bourse par an, "
                "taux sans risque de 0 %. "
                "N/A : indicateur non calculable.",
                style={
                    "color": colors["muted"],
                    "fontSize": "12px",
                },
            ),
        ]
    )

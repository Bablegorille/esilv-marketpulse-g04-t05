
import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

from luxury_market import load_luxury_snapshot

COLORS = {
    "background": "#171614",
    "card": "#25231F",
    "gold": "#C9AE78",
    "orange": "#E68D4C",
    "ivory": "#F5F0E6",
    "muted": "#A1A1AA",
    "green": "#75B798",
    "red": "#D97777",
}

ASSETS = {
    "LVMH": COLORS["gold"],
    "HERMES": COLORS["orange"],
    "CAC40": COLORS["ivory"],
}

app = Dash(__name__)
app.title = "MarketPulse | Luxury Equity Duel"

def card_style():
    return {
        "backgroundColor": COLORS["card"],
        "padding": "22px",
        "borderRadius": "12px",
        "flex": "1",
        "minWidth": "180px",
    }


def make_card(ticker, value):
    color = COLORS["green"] if value >= 0 else COLORS["red"]

    return html.Div(
        [
            html.P(
                ticker,
                style={
                    "color": ASSETS[ticker],
                    "fontWeight": "bold",
                    "fontSize": "15px",
                },
            ),
            html.H2(
                f"{value:+.2f}%",
                style={"color": color, "margin": "8px 0"},
            ),
            html.P(
                "Performance sur la période",
                style={"color": COLORS["muted"], "fontSize": "12px"},
            ),
        ],
        style=card_style(),
    )


def chart_layout(title, y_title):
    return {
        "title": title,
        "paper_bgcolor": COLORS["card"],
        "plot_bgcolor": COLORS["card"],
        "font": {"color": COLORS["ivory"]},
        "xaxis": {"title": "Date", "gridcolor": "#44403A"},
        "yaxis": {"title": y_title, "gridcolor": "#44403A"},
        "margin": {"l": 55, "r": 25, "t": 65, "b": 45},
        "legend": {"orientation": "h", "y": -0.2},
        "hovermode": "x unified",
    }


def make_base_100(snapshot):
    figure = go.Figure()

    for ticker, color in ASSETS.items():
        series = snapshot["base_100"][ticker]

        figure.add_trace(
            go.Scatter(
                x=[row["date"] for row in series],
                y=[row["value"] for row in series],
                mode="lines",
                name=ticker,
                line={"color": color, "width": 2.5},
            )
        )

    figure.update_layout(
        **chart_layout(
            "Luxury Equity Duel — Base 100",
            "Performance index",
        )
    )

    return figure


def make_spread_chart(snapshot):
    spread = snapshot["luxury_spread"]

    figure = go.Figure()

    figure.add_trace(
        go.Scatter(
            x=[row["date"] for row in spread],
            y=[row["value"] for row in spread],
            mode="lines",
            name="Hermès - LVMH",
            line={"color": COLORS["orange"], "width": 2},
            fill="tozeroy",
        )
    )

    figure.add_hline(y=0, line_dash="dash", line_color=COLORS["muted"])

    figure.update_layout(
        **chart_layout(
            "Luxury Spread — Hermès vs LVMH",
            "Écart en points d'indice",
        )
    )

    return figure



def make_relative_chart(snapshot):
    figure = go.Figure()

    tickers = ["LVMH", "HERMES"]
    values = [
        snapshot["relative_performance"][ticker]
        for ticker in tickers
    ]

    colors = [
        COLORS["gold"] if value >= 0 else COLORS["red"]
        for value in values
    ]

    figure.add_trace(
        go.Bar(
            x=tickers,
            y=values,
            marker_color=colors,
            text=[f"{value:+.2f} pts" for value in values],
            textposition="outside",
        )
    )

    figure.add_hline(
        y=0,
        line_dash="dash",
        line_color=COLORS["ivory"],
    )

    figure.update_layout(
        title="Performance relative vs CAC 40",
        paper_bgcolor=COLORS["card"],
        plot_bgcolor=COLORS["card"],
        font={"color": COLORS["ivory"]},
        xaxis_title="Entreprise",
        yaxis_title="Écart de performance (points)",
        margin={"l": 65, "r": 30, "t": 65, "b": 50},
        showlegend=False,
    )

    return figure



app.layout = html.Div(
    [
        html.Div(
            [
                html.H1(
                    "MarketPulse",
                    style={
                        "color": COLORS["gold"],
                        "fontSize": "38px",
                        "marginBottom": "4px",
                    },
                ),
                html.P(
                    "THE LUXURY EQUITY DUEL",
                    style={
                        "color": COLORS["muted"],
                        "letterSpacing": "4px",
                        "fontSize": "12px",
                    },
                ),
            ],
            style={"marginBottom": "30px"},
        ),

        html.Div(
            [
                html.Label(
                    "Période d'analyse",
                    style={"color": COLORS["ivory"]},
                ),
                dcc.Dropdown(
                    id="period-filter",
                    options=[
                        {"label": "3 mois", "value": "3mo"},
                        {"label": "6 mois", "value": "6mo"},
                        {"label": "1 an", "value": "1y"},
                        {"label": "2 ans", "value": "2y"},
                    ],
                    value="1y",
                    clearable=False,
                    style={"color": "#171614", "width": "220px"},
                ),
            ],
            style={"marginBottom": "25px"},
        ),

        html.Div(
            id="performance-cards",
            style={
                "display": "flex",
                "gap": "18px",
                "flexWrap": "wrap",
                "marginBottom": "25px",
            },
        ),

        dcc.Loading(
            [
                dcc.Graph(id="base-100-chart"),
                dcc.Graph(id="spread-chart"),
                dcc.Graph(id="relative-chart"),
            ],
            type="circle",
        ),

        html.Div(
            [
                html.H2(
                    "Risk Analysis",
                    style={"color": COLORS["gold"]},
                ),
                html.P(
                    "Emplacement réservé aux indicateurs de risque : "
                    "volatilité annualisée, Sharpe Ratio, "
                    "Maximum Drawdown et volatilité glissante.",
                    style={"color": COLORS["muted"]},
                ),
                html.P(
                    "Module en attente d'intégration.",
                    style={"color": COLORS["orange"]},
                ),
            ],
            style={
                **card_style(),
                "marginTop": "25px",
                "border": "1px solid #66583D",
            },
        ),

        html.P(
            "MarketPulse | ESILV — Projet Market Data",
            style={
                "color": COLORS["muted"],
                "textAlign": "center",
                "fontSize": "11px",
                "marginTop": "35px",
            },
        ),
    ],
    style={
        "backgroundColor": COLORS["background"],
        "minHeight": "100vh",
        "padding": "35px",
        "fontFamily": "Arial, sans-serif",
    },
)


@app.callback(
    Output("performance-cards", "children"),
    Output("base-100-chart", "figure"),
    Output("spread-chart", "figure"),
    Output("relative-chart", "figure"),
    Input("period-filter", "value"),
)
def update_dashboard(period):
    try:
        snapshot = load_luxury_snapshot(period=period)

        cards = [
            make_card(ticker, snapshot["period_returns"][ticker])
            for ticker in ASSETS
        ]

        return (
            cards,
            make_base_100(snapshot),
            make_spread_chart(snapshot),
            make_relative_chart(snapshot),
        )

    except Exception as error:
        empty_figure = go.Figure()
        empty_figure.update_layout(
            paper_bgcolor=COLORS["card"],
            plot_bgcolor=COLORS["card"],
            font={"color": COLORS["ivory"]},
            title="Données temporairement indisponibles",
        )

        message = html.Div(
            f"Impossible de charger les données : {error}",
            style={"color": COLORS["red"]},
        )

        return [message], empty_figure, empty_figure, empty_figure


if __name__ == "__main__":
    app.run(debug=False)

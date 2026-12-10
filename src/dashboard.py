from dash import Dash, html

from main import build_market_snapshot

app = Dash(__name__)
snapshot = build_market_snapshot()

provider = snapshot["provider"]
lookback = snapshot["lookback"]
interval = snapshot["interval"]
instrument = snapshot["instrument"]
benchmark = snapshot["benchmark"]
instrument_return = snapshot["instrument_return"]
benchmark_return = snapshot["benchmark_return"]
relative_performance = snapshot["relative_performance"]


def indicator(title, value):
    return html.Div([
        html.H3(title),
        html.P(value),
    ])


context = html.Div([
    html.P(f"Provider: {provider}"),
    html.P(f"Instrument: {instrument['ticker']} - {instrument['name']}"),
    html.P(f"Benchmark: {benchmark['ticker']} - {benchmark['name']}"),
    html.P(f"Lookback: {lookback}"),
    html.P(f"Interval: {interval}"),
])

performance = html.Div([
    indicator("Instrument Return", f"{instrument_return:+.2f}%"),
    indicator("Benchmark Return", f"{benchmark_return:+.2f}%"),
    indicator("Relative Performance", f"{relative_performance:+.2f} pts"),
])

app.layout = html.Div([
    html.H1("MarketPulse"),
    html.P("Instrument vs Benchmark market comparison"),
    context,
    performance,
])

if __name__ == "__main__":
    app.run(debug=False)

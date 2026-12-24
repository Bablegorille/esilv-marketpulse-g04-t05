from .symbols import get_yahoo_symbol
from .yahoo_provider import fetch_yahoo_prices

LUXURY_TICKERS = ("LVMH", "HERMES", "CAC40")


def fetch_luxury_prices(period="1y"):
    """Retrieve daily historical prices for the luxury comparison."""

    market_data = {}

    for ticker in LUXURY_TICKERS:
        yahoo_symbol = get_yahoo_symbol(ticker)

        prices = fetch_yahoo_prices(
            yahoo_symbol,
            period=period,
            interval="1d",
        )

        if not prices:
            raise ValueError(f"No market data returned for {ticker}")

        market_data[ticker] = [
            {**row, "ticker": ticker} for row in prices
        ]

    return market_data

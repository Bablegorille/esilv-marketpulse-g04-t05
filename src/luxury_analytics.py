from math import isfinite


def clean_prices(prices):
    """Remove invalid prices and duplicate dates."""

    cleaned = {}

    for row in prices:
        try:
            close = float(row["close"])
            date = row["date"]
        except (KeyError, TypeError, ValueError):
            continue

        if not date or not isfinite(close) or close <= 0:
            continue

        cleaned[date] = {**row, "close": close}

    return cleaned


def align_market_data(market_data):
    """Align financial instruments on common trading dates."""

    if not market_data:
        raise ValueError("No market data available.")

    indexed = {
        ticker: clean_prices(prices)
        for ticker, prices in market_data.items()
    }

    common_dates = sorted(
        set.intersection(
            *(set(prices) for prices in indexed.values())
        )
    )

    if len(common_dates) < 2:
        raise ValueError("Not enough common trading dates.")

    return {
        ticker: [prices[date] for date in common_dates]
        for ticker, prices in indexed.items()
    }

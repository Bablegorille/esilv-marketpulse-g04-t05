from math import isfinite

from analytics import (
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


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

    indexed = {ticker: clean_prices(prices) for ticker, prices in market_data.items()}

    common_dates = sorted(set.intersection(*(set(prices) for prices in indexed.values())))

    if len(common_dates) < 2:
        raise ValueError("Not enough common trading dates.")

    return {ticker: [prices[date] for date in common_dates] for ticker, prices in indexed.items()}


def calculate_daily_returns(prices):
    """Calculate returns between consecutive trading observations."""

    returns = []

    for i in range(1, len(prices)):
        previous = prices[i - 1]["close"]
        current = prices[i]["close"]
        daily_return = (current / previous - 1) * 100

        returns.append({"date": prices[i]["date"], "value": daily_return})

    return returns


def build_luxury_snapshot(market_data):
    """Build the financial analysis for the luxury dashboard."""

    aligned = align_market_data(market_data)

    base_100 = {}
    period_returns = {}
    daily_returns = {}

    for ticker, prices in aligned.items():
        base_100[ticker] = calculate_base_100(prices)
        period_returns[ticker] = calculate_period_return(prices)
        daily_returns[ticker] = calculate_daily_returns(prices)

    relative_performance = {}
    benchmark_return = period_returns["CAC40"]

    for ticker in ("LVMH", "HERMES"):
        relative_performance[ticker] = calculate_relative_performance(
            period_returns[ticker],
            benchmark_return,
        )

    return {
        "prices": aligned,
        "base_100": base_100,
        "period_returns": period_returns,
        "daily_returns": daily_returns,
        "relative_performance": relative_performance,
        "luxury_spread": calculate_luxury_spread(base_100),
    }
    }
def calculate_luxury_spread(base_100):
    """Measure Hermes outperformance relative to LVMH."""

    spread = []

    for hermes, lvmh in zip(
        base_100["HERMES"],
        base_100["LVMH"],
        strict=True,
    ):
        difference = hermes["value"] - lvmh["value"]
        spread.append({"date": hermes["date"], "value": difference})

    return spread

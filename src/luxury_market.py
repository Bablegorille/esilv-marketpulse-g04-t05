from luxury_analytics import build_luxury_snapshot
from providers.luxury_provider import fetch_luxury_prices


def load_luxury_snapshot(period="1y"):
    """Retrieve and analyse luxury market data."""

    market_data = fetch_luxury_prices(period=period)

    return build_luxury_snapshot(market_data)


def main():
    snapshot = load_luxury_snapshot()

    print("=== MarketPulse - Luxury Equity Duel ===")

    for ticker, performance in snapshot["period_returns"].items():
        observations = len(snapshot["prices"][ticker])

        print(f"{ticker}: {performance:+.2f}%")
        print(f"Observations: {observations}")

    spread = snapshot["luxury_spread"][-1]["value"]

    print(f"Luxury Spread: {spread:+.2f} percentage points")


if __name__ == "__main__":
    main()

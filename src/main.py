
import json
from pathlib import Path

from analytics import (
    align_series,
    calculate_period_return,
    calculate_relative_performance,
    calculate_base_100,
)

from providers.bloomberg_provider import (
    fetch_bloomberg_prices,
    provider_label,
)


LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"

INSTRUMENTS_PATH = Path("data/sample/instruments.json")


def load_instruments():
    with open(INSTRUMENTS_PATH, encoding="utf-8") as file:
        return json.load(file)


def build_market_snapshot():
    # Load market configuration
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    # Retrieve Bloomberg data
    instrument_prices = fetch_bloomberg_prices(
        instrument["ticker"]
    )

    benchmark_prices = fetch_bloomberg_prices(
        benchmark["ticker"]
    )

    if not instrument_prices or not benchmark_prices:
        raise ValueError("No market data returned.")

    # Align both series
    aligned_instrument, aligned_benchmark = align_series(
        instrument_prices,
        benchmark_prices,
    )

    if not aligned_instrument or not aligned_benchmark:
        raise ValueError("No common dates found.")

    # Calculate period returns
    instrument_return = calculate_period_return(
        aligned_instrument
    )

    benchmark_return = calculate_period_return(
        aligned_benchmark
    )

    # Build the shared market snapshot
    return {
        "provider": provider_label(),
        "lookback": LOOKBACK_LABEL,
        "interval": INTERVAL_LABEL,
        "instrument": {
            "ticker": instrument["ticker"],
            "name": instrument["name"],
        },
        "benchmark": {
            "ticker": benchmark["ticker"],
            "name": benchmark["name"],
        },
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": calculate_relative_performance(
            instrument_return,
            benchmark_return,
        ),
        "instrument_base_100": calculate_base_100(
            aligned_instrument
        ),
        "benchmark_base_100": calculate_base_100(
            aligned_benchmark
        ),
    }


def main():
    snapshot = build_market_snapshot()

    instrument = snapshot["instrument"]
    benchmark = snapshot["benchmark"]

    print("=== MarketPulse ===")
    print()
    print("Provider")
    print(snapshot["provider"])
    print()

    print("Market configuration")
    print(f"Instrument : {instrument['ticker']} - {instrument['name']}")
    print(f"Benchmark  : {benchmark['name']}")
    print(f"Period     : {snapshot['lookback']}")
    print(f"Interval   : {snapshot['interval']}")
    print()

    print("Market returns")
    print(f"Instrument return : {snapshot['instrument_return']:+.2f}%")
    print(f"Benchmark return  : {snapshot['benchmark_return']:+.2f}%")
    print()

    print("Relative performance")
    print(
        f"{instrument['ticker']} vs {benchmark['ticker']} : "
        f"{snapshot['relative_performance']:+.2f} percentage points"
    )

    print()
    print("Base 100")

    instrument_base = snapshot["instrument_base_100"]
    benchmark_base = snapshot["benchmark_base_100"]

    print(
        f"{instrument['ticker']} : "
        f"{instrument_base[0]['value']:.2f} -> "
        f"{instrument_base[-1]['value']:.2f}"
    )

    print(
        f"{benchmark['ticker']} : "
        f"{benchmark_base[0]['value']:.2f} -> "
        f"{benchmark_base[-1]['value']:.2f}"
    )

    print()
    print("Observations")
    print(f"{instrument['ticker']}: {len(instrument_base)}")
    print(f"{benchmark['ticker']}: {len(benchmark_base)}")


if __name__ == "__main__":
    main()

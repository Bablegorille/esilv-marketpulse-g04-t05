from datetime import date, timedelta
from math import sqrt

import pytest

from luxury_market import load_luxury_snapshot
from providers import luxury_provider
from risk import build_risk_snapshot


def test_common_dates_drive_performance_and_risk(monkeypatch):
    prices = {
        "MC.PA": [100, 500, 120, 90],
        "RMS.PA": [200, None, 220, 240],
        "^FCHI": [100, 101, 102, 105],
    }

    def fetch(ticker, period, interval):
        assert (period, interval) == ("6mo", "1d")
        return [
            {"date": f"2026-01-0{i}", "close": price}
            for i, price in enumerate(prices[ticker], start=5)
            if price is not None
        ]

    monkeypatch.setattr(luxury_provider, "fetch_yahoo_prices", fetch)
    snapshot = load_luxury_snapshot(period="6mo")
    risk = build_risk_snapshot(snapshot)

    # The 500 peak is on a date with no Hermes price, so it must be excluded.
    assert [row["date"] for row in snapshot["luxury_spread"]] == [
        "2026-01-05",
        "2026-01-07",
        "2026-01-08",
    ]
    assert snapshot["relative_performance"] == pytest.approx({"LVMH": -15, "HERMES": 15})
    assert snapshot["luxury_spread"][-1]["value"] == pytest.approx(30)
    assert risk["LVMH"]["max_drawdown"] == pytest.approx(25)
    assert risk["HERMES"]["max_drawdown"] == 0
    assert risk["LVMH"]["annualized_volatility"] == pytest.approx(45 * sqrt(252 / 2))
    assert risk["LVMH"]["rolling_volatility"] == []


@pytest.mark.parametrize("count", [30, 31, 32])
def test_first_rolling_estimate(monkeypatch, count):
    start = date(2026, 1, 1)

    def fetch(ticker, period, interval):
        return [
            {"date": (start + timedelta(days=i)).isoformat(), "close": 100 if i == 0 else 110}
            for i in range(count)
        ]

    monkeypatch.setattr(luxury_provider, "fetch_yahoo_prices", fetch)
    risk = build_risk_snapshot(load_luxury_snapshot())
    for metrics in risk.values():
        series = metrics["rolling_volatility"]
        assert len(series) == count - 30
        if count >= 31:
            assert series[0]["date"] == "2026-01-31"
            # One return of 10% followed by 29 zero returns.
            assert series[0]["value"] == pytest.approx(10 * sqrt(252 / 30))
        if count == 32:
            assert series[1]["value"] == 0

import pytest

from luxury_analytics import (
    align_market_data,
    build_luxury_snapshot,
    clean_prices,
)


def test_clean_prices():
    prices = [
        {"date": "2026-01-02", "close": 100},
        {"date": "2026-01-02", "close": 105},
        {"date": "2026-01-05", "close": 0},
        {"date": "2026-01-06", "close": -10},
        {"date": "2026-01-07", "close": None},
        {"date": "2026-01-08", "close": float("nan")},
    ]

    cleaned = clean_prices(prices)

    assert len(cleaned) == 1
    assert cleaned["2026-01-02"]["close"] == 105


def test_align_three_instruments():
    market_data = {
        "LVMH": [
            {"date": "2026-01-02", "close": 100},
            {"date": "2026-01-05", "close": 110},
            {"date": "2026-01-06", "close": 115},
        ],
        "HERMES": [
            {"date": "2026-01-02", "close": 200},
            {"date": "2026-01-05", "close": 220},
        ],
        "CAC40": [
            {"date": "2026-01-02", "close": 500},
            {"date": "2026-01-05", "close": 510},
        ],
    }

    aligned = align_market_data(market_data)

    for prices in aligned.values():
        assert len(prices) == 2
        assert prices[0]["date"] == "2026-01-02"
        assert prices[1]["date"] == "2026-01-05"


def test_empty_market_data():
    with pytest.raises(ValueError):
        align_market_data({})


def test_insufficient_common_dates():
    market_data = {
        "LVMH": [{"date": "2026-01-02", "close": 100}],
        "HERMES": [{"date": "2026-01-05", "close": 200}],
    }

    with pytest.raises(ValueError):
        align_market_data(market_data)


def test_luxury_snapshot():
    market_data = {
        "LVMH": [
            {"date": "2026-01-02", "ticker": "LVMH", "close": 100},
            {"date": "2026-01-05", "ticker": "LVMH", "close": 110},
        ],
        "HERMES": [
            {"date": "2026-01-02", "ticker": "HERMES", "close": 200},
            {"date": "2026-01-05", "ticker": "HERMES", "close": 240},
        ],
        "CAC40": [
            {"date": "2026-01-02", "ticker": "CAC40", "close": 500},
            {"date": "2026-01-05", "ticker": "CAC40", "close": 525},
        ],
    }

    snapshot = build_luxury_snapshot(market_data)

    assert snapshot["period_returns"]["LVMH"] == pytest.approx(10)
    assert snapshot["period_returns"]["HERMES"] == pytest.approx(20)
    assert snapshot["period_returns"]["CAC40"] == pytest.approx(5)

    assert snapshot["base_100"]["LVMH"][0]["value"] == pytest.approx(100)
    assert snapshot["base_100"]["LVMH"][-1]["value"] == pytest.approx(110)

    assert snapshot["daily_returns"]["HERMES"][0]["value"] == pytest.approx(20)

    assert snapshot["relative_performance"]["LVMH"] == pytest.approx(5)
    assert snapshot["relative_performance"]["HERMES"] == pytest.approx(15)

    assert snapshot["luxury_spread"][0]["value"] == pytest.approx(0)
    assert snapshot["luxury_spread"][-1]["value"] == pytest.approx(10)

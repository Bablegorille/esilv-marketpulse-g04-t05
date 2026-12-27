from math import sqrt

import pytest

from risk import (
    calculate_annualized_volatility,
    calculate_drawdown_series,
    calculate_rolling_volatility,
    calculate_sharpe_ratio,
)


def test_annualized_volatility():
    returns = [{"value": 1.0}, {"value": 3.0}]

    result = calculate_annualized_volatility(returns)

    assert result == pytest.approx(sqrt(2) * sqrt(252))


def test_sharpe_ratio():
    returns = [{"value": 1.0}, {"value": 3.0}]

    expected = (2 * 252) / sqrt(2 * 252)

    assert calculate_sharpe_ratio(returns) == pytest.approx(expected)


def test_zero_volatility():
    returns = [{"value": 2.0}, {"value": 2.0}]

    assert calculate_annualized_volatility(returns) == 0
    assert calculate_sharpe_ratio(returns) is None


def test_insufficient_data():
    assert calculate_annualized_volatility([]) is None
    assert calculate_sharpe_ratio([]) is None
    assert calculate_annualized_volatility([{"value": 1.0}]) is None


def test_drawdown_series():
    prices = [
        {"date": "2026-01-02", "close": 100},
        {"date": "2026-01-05", "close": 120},
        {"date": "2026-01-06", "close": 90},
    ]

    result = calculate_drawdown_series(prices)

    assert result[-1]["value"] == pytest.approx(25.0)


def test_rolling_volatility():
    returns = [{"date": str(i), "value": float(i % 2)} for i in range(35)]

    result = calculate_rolling_volatility(returns)

    assert len(result) == 6
    assert result[0]["date"] == "29"
    assert result[0]["value"] == pytest.approx(sqrt(7.5 / 29) * sqrt(252))


def test_insufficient_rolling_data():
    assert calculate_rolling_volatility([]) == []


def test_invalid_rolling_window():
    with pytest.raises(ValueError):
        calculate_rolling_volatility([], window=1)


def test_risk_snapshot():
    from luxury_analytics import build_luxury_snapshot
    from risk import build_risk_snapshot

    market_data = {}

    for ticker in ("LVMH", "HERMES", "CAC40"):
        market_data[ticker] = [
            {"date": "2026-01-02", "ticker": ticker, "close": 100},
            {"date": "2026-01-05", "ticker": ticker, "close": 120},
            {"date": "2026-01-06", "ticker": ticker, "close": 90},
        ]

    snapshot = build_luxury_snapshot(market_data)
    risk = build_risk_snapshot(snapshot)

    assert set(risk) == {"LVMH", "HERMES", "CAC40"}

    for metrics in risk.values():
        assert metrics["max_drawdown"] == pytest.approx(25.0)
        assert metrics["annualized_volatility"] > 0
        assert metrics["sharpe_ratio"] is not None
        assert metrics["rolling_volatility"] == []

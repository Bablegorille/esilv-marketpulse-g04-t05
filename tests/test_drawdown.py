import pytest

from analytics import calculate_max_drawdown


def test_calculate_max_drawdown():
    prices = [
        {"close": 100},
        {"close": 120},
        {"close": 90},
        {"close": 110},
    ]

    assert calculate_max_drawdown(prices) == pytest.approx(25.0)


def test_calculate_max_drawdown_empty():
    assert calculate_max_drawdown([]) == 0.0

import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def test_align_series():
    instrument = [{"date": "2026-09-01", "close": 100}]
    benchmark = [
        {"date": "2026-09-01", "close": 200},
        {"date": "2026-09-02", "close": 210},
    ]

    a, b = align_series(instrument, benchmark)

    assert (a, b) == (instrument, benchmark[:1])


def test_period_return():
    prices = [{"close": 100}, {"close": 110}]
    assert calculate_period_return(prices) == pytest.approx(10.0)


def test_base_100_single_observation():
    prices = [{"date": "2026-09-01", "ticker": "AAPL", "close": 150}]
    assert calculate_base_100(prices)[0]["value"] == 100.0


def test_period_return_zero_price():
    with pytest.raises(ZeroDivisionError):
        calculate_period_return([{"close": 0}, {"close": 100}])


def test_relative_performance():
    assert calculate_relative_performance(6.48, 2.15) == pytest.approx(4.33)


def test_log_return():
    from analytics import calculate_log_return

    assert calculate_log_return(100, 110) == pytest.approx(9.531, abs=0.001)

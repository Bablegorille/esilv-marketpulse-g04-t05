import pytest

from providers import luxury_provider


def test_fetch_luxury_prices(monkeypatch):
    calls = []

    def fake_fetch(ticker, period, interval):
        calls.append((ticker, period, interval))

        return [
            {"date": "2026-01-02", "ticker": ticker, "close": 100},
        ]

    monkeypatch.setattr(luxury_provider, "fetch_yahoo_prices", fake_fetch)

    data = luxury_provider.fetch_luxury_prices()

    assert calls == [
        ("MC.PA", "1y", "1d"),
        ("RMS.PA", "1y", "1d"),
        ("^FCHI", "1y", "1d"),
    ]

    assert set(data) == {"LVMH", "HERMES", "CAC40"}
    assert data["LVMH"][0]["ticker"] == "LVMH"
    assert data["HERMES"][0]["ticker"] == "HERMES"
    assert data["CAC40"][0]["ticker"] == "CAC40"


def test_fetch_luxury_prices_no_data(monkeypatch):
    def fake_fetch(ticker, period, interval):
        return []

    monkeypatch.setattr(luxury_provider, "fetch_yahoo_prices", fake_fetch)

    with pytest.raises(ValueError, match="No market data returned"):
        luxury_provider.fetch_luxury_prices()

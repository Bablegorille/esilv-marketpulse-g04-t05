import json
from pathlib import Path

ACCESS_MODE = "APPROVED_SAMPLE"

BLOOMBERG_IDENTIFIERS = {
    "AAPL": "AAPL US Equity",
    "SP500": "SPX Index",
}

REFERENCE_SAMPLE = Path(
    "data/sample/bloomberg_reference_sample.json"
)


def load_bloomberg_reference_sample(path=REFERENCE_SAMPLE):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def find_reference_series(payload, provider_identifier):
    for series in payload["series"]:
        if series["provider_identifier"] == provider_identifier:
            return series

    raise ValueError(f"Series not found: {provider_identifier}")


def normalize_reference_series(series):
    return [
        {
            "date": obs["observation_date"],
            "ticker": series["canonical_ticker"],
            "open": float(obs["open_value"]),
            "high": float(obs["high_value"]),
            "low": float(obs["low_value"]),
            "close": float(obs["close_value"]),
            "volume": int(obs["volume_value"]),
        }
        for obs in series["observations"]
    ]


def fetch_raw_bloomberg_history(identifier, start_date, end_date):
    raise NotImplementedError


def normalize_bloomberg_history(raw_data, canonical_ticker):
    raise NotImplementedError


def fetch_bloomberg_prices(canonical_ticker):
    identifier = BLOOMBERG_IDENTIFIERS[canonical_ticker]

    if ACCESS_MODE == "APPROVED_SAMPLE":
        payload = load_bloomberg_reference_sample()
        series = find_reference_series(payload, identifier)

        if series["canonical_ticker"] != canonical_ticker:
            raise ValueError("Sample ticker mismatch")

        return normalize_reference_series(series)

    raise NotImplementedError("LIVE access not implemented")


def provider_label():
    if ACCESS_MODE == "LIVE":
        return "Bloomberg - LIVE"

    return "Bloomberg stage - APPROVED_SAMPLE"
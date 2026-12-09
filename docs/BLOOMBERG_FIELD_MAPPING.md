# Bloomberg Field Mapping

## Access mode

APPROVED_SAMPLE

- Source: `data/sample/bloomberg_reference_sample.json`
- Reference: `labs/10_BLOOMBERG_INSTRUCTOR_REFERENCE.md`
- Live connectivity: **not demonstrated**

The fixture is an instructor-approved teaching sample (`"is_live_bloomberg_output": false`).
Its values are illustrative teaching values, not certified Bloomberg observations.

## Market instruments

| Role | Canonical ticker | Bloomberg identifier |
|---|---|---|
| Instrument | AAPL | AAPL US Equity |
| Benchmark | SP500 | SPX Index |

The canonical tickers `AAPL` and `SP500` are the only tickers allowed after normalization.
Bloomberg identifiers stay inside `src/providers/bloomberg_provider.py`.

## Inspected input

| Item | Instrument | Benchmark |
|---|---|---|
| `provider_identifier` | AAPL US Equity | SPX Index |
| `canonical_ticker` in the sample | AAPL | SP500 |
| `role` in the sample | instrument | benchmark |
| Number of observations | 21 | 21 |
| First date | 2026-09-01 | 2026-09-01 |
| Last date | 2026-09-30 | 2026-09-30 |
| Missing values | none | none |

Input structure:

```text
payload
└── series[]                  one entry per identifier
    ├── role
    ├── canonical_ticker
    ├── provider_identifier
    └── observations[]        one entry per trading day
        ├── observation_date
        ├── open_value
        ├── high_value
        ├── low_value
        ├── close_value
        └── volume_value
```

## Field mapping

| MarketPulse field | Source field or mapping | Type | Status / notes |
|---|---|---|---|
| date | `observation_date` | str | teaching wrapper key, already `YYYY-MM-DD` |
| ticker | application mapping (`canonical_ticker` of the series) | str | AAPL or SP500, never the Bloomberg identifier |
| open | `open_value` | float | teaching wrapper key |
| high | `high_value` | float | teaching wrapper key |
| low | `low_value` | float | teaching wrapper key |
| close | `close_value` | float | teaching wrapper key |
| volume | `volume_value` | int | teaching wrapper key; always `0` for SPX Index |

**Important:** the keys `observation_date`, `open_value`, `high_value`, `low_value`,
`close_value` and `volume_value` are **teaching wrapper keys**.
They are **not** Bloomberg LIVE field mnemonics and must not be presented as such.

## TD10 handoff

- Access mode: APPROVED_SAMPLE
- Instrument identifier: AAPL US Equity → canonical ticker AAPL
- Benchmark identifier: SPX Index → canonical ticker SP500
- Date representation: string `YYYY-MM-DD`, no conversion needed
- Input structure: JSON object, list `series`, each with a list `observations`
- Missing fields: none
- Special normalization notes:
  - select the series by `provider_identifier`;
  - check that the series `canonical_ticker` matches the requested ticker;
  - convert `open/high/low/close` to `float` and `volume` to `int`;
  - benchmark volume is `0` (an index has no traded volume): keep it, do not use it in analytics;
  - both series share the same 21 dates, but `align_series()` must still be used.
- Expected canonical reference: `data/sample/bloomberg_reference_expected.json`
  (42 rows: 21 AAPL followed by 21 SP500)
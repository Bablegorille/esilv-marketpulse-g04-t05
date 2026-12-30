# Checkpoint B — Collaboration and Data

## Student
- Name: Pablo Josse
- GitHub: @pablo667PGM

## Contribution
- Branch: feat/yfinance-requirements
- Commit: 6a007a3 — add yfinance dependency
- Pull request: [#11](https://github.com/Bablegorille/esilv-marketpulse-g04-t05/pull/11), merged 27 November 2026
- Reviewed Alice's [PR #6](https://github.com/Bablegorille/esilv-marketpulse-g04-t05/pull/6) on 30 December 2026: approval and [technical comment](https://github.com/Bablegorille/esilv-marketpulse-g04-t05/pull/6#issuecomment-8237273997) on handling empty price lists to avoid IndexError. The historical branch was not merged.

## Work and explanation
The historical TD08 revision aaeb7e0 was checked out in a separate worktree. MarketPulse ran successfully with the Yahoo Finance provider via yfinance on 30 December 2026, using AAPL and S&P 500, a one-month lookback and daily frequency. Both series returned 22 observations. The same period and frequency are essential for a meaningful comparison.

The individual contribution in PR #11 added the yfinance dependency; the provider implementation is team work. A successful retrospective remote retrieval is evidence of execution, not a claim that the provider was individually implemented.

## Recovery limitations
The evidence was captured retrospectively using Windows/JupyterLab with technical assistance. The instructor must accept the recovery format and timing. B2 was completed retrospectively through a personal approval and a technically assisted comment posted by Pablo.

## Evidence
- 01_pull_request.png
- 02_code_review.png
- 03_yahoo_market_data.png
- 04_instrument_benchmark.png
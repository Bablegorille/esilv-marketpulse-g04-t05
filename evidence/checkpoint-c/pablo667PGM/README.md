# Checkpoint C — Integration and Release

## Student
- Name: Pablo Josse
- GitHub: @pablo667PGM

## Contributions and Git trace
- [PR #16](https://github.com/Bablegorille/esilv-marketpulse-g04-t05/pull/16) — Dash integration; merged 10 December 2026 (33e291d), with Alice's approval.
- [PR #18](https://github.com/Bablegorille/esilv-marketpulse-g04-t05/pull/18) — lint CI; [PR #19](https://github.com/Bablegorille/esilv-marketpulse-g04-t05/pull/19) — pytest CI.
- [PR #30](https://github.com/Bablegorille/esilv-marketpulse-g04-t05/pull/30) — luxury pipeline tests (3af3c77) and dashboard documentation (d4ec998), merged 28 December 2026.
- Shared team application: final Luxury Equity Duel dashboard and risk metrics; not claimed as exclusively individual work.

## Work and explanation
The CORE terminal path used the authorized Bloomberg APPROVED_SAMPLE mode; this is not live Bloomberg connectivity. The shared dashboard ran with real Yahoo Finance data for LVMH, Hermes and CAC 40. Base 100 normalizes the starting price to 100. Relative performance subtracts benchmark return from instrument return.

The same application was reproduced from a fresh clone of main at 5f37cee, with a separate Python 3.13.9 virtual environment. Dependencies installed successfully and pip check found no broken requirements. Both src/main.py and src/luxury_market.py ran. Dash opened successfully from the clean environment (HTTP 200); 27 pytest tests passed. Python 3.12 is the README recommendation, but 3.13.9 was actually used.

## Recovery limitations
The screenshots represent the actual state on 30 December 2026, captured using Windows/JupyterLab with technical assistance. They are retrospective rather than screenshots captured during TD09–TD12. The final dashboard is the team's luxury extension, using daily data and a one-year default period. Individual understanding and instructor approval of the recovery format remain necessary.

## Evidence
- 01_final_market_data.png
- 02_dash_dashboard.png
- 03_final_pull_request.png
- 04_reproducible_run.png

## Supporting execution evidence
- 01_extra_luxury_data.png — final Yahoo extension terminal output
- 04_extra_clone_setup.png — clone and virtual environment setup (installation in progress at capture)
- 04_extra_core_run.png — clean CORE execution
- 04_extra_dashboard.png — clean-environment dashboard
- 04_extra_tests.png — pytest result
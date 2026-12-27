from math import sqrt
from statistics import mean, stdev

from analytics import calculate_max_drawdown

TRADING_DAYS = 252
RISK_FREE_RATE = 0.0
ROLLING_WINDOW = 30


def calculate_annualized_volatility(returns):
    """Calculate annualized volatility in percent."""

    if len(returns) < 2:
        return None

    values = [row["value"] for row in returns]

    return stdev(values) * sqrt(TRADING_DAYS)


def calculate_sharpe_ratio(returns, risk_free_rate=RISK_FREE_RATE):
    """Calculate the annualized Sharpe ratio."""

    volatility = calculate_annualized_volatility(returns)

    if volatility is None or volatility == 0:
        return None

    values = [row["value"] for row in returns]
    annualized_return = mean(values) * TRADING_DAYS

    return (annualized_return - risk_free_rate) / volatility


def calculate_drawdown_series(prices):
    """Calculate drawdown from the running peak in percent."""

    if not prices:
        return []

    peak = prices[0]["close"]
    result = []

    for row in prices:
        close = row["close"]
        peak = max(peak, close)

        drawdown = (peak - close) / peak * 100

        result.append(
            {
                "date": row["date"],
                "value": drawdown,
            }
        )

    return result


def calculate_rolling_volatility(returns, window=ROLLING_WINDOW):
    """Calculate rolling annualized volatility."""

    if window < 2:
        raise ValueError("Window must be at least 2.")

    result = []

    for i in range(window - 1, len(returns)):
        observations = returns[i - window + 1 : i + 1]

        volatility = calculate_annualized_volatility(observations)

        result.append(
            {
                "date": returns[i]["date"],
                "value": volatility,
            }
        )

    return result


def build_risk_snapshot(snapshot):
    """Build risk indicators for all financial instruments."""

    risk = {}

    for ticker, prices in snapshot["prices"].items():
        returns = snapshot["daily_returns"][ticker]

        risk[ticker] = {
            "annualized_volatility": calculate_annualized_volatility(returns),
            "sharpe_ratio": calculate_sharpe_ratio(returns),
            "max_drawdown": (calculate_max_drawdown(prices) if prices else None),
            "drawdown": calculate_drawdown_series(prices),
            "rolling_volatility": calculate_rolling_volatility(returns),
        }

    return risk

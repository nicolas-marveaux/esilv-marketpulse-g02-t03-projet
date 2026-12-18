"""Performance : rendements, base 100, performance relative."""

from src.config import BENCHMARK


def daily_returns(prices):
    """r_t = P_t / P_(t-1) - 1"""
    return prices.pct_change().dropna()


def period_return(prices):
    """R = P_fin / P_0 - 1, en %."""
    return (prices.iloc[-1] / prices.iloc[0] - 1) * 100


def base_100(prices):
    """B_t = 100 x P_t / P_0"""
    return 100 * prices / prices.iloc[0]


def relative_performance(prices, benchmark=BENCHMARK):
    """R_action - R_indice, en points de pourcentage."""
    returns = period_return(prices)
    return returns.drop(benchmark) - returns[benchmark]


def monthly_returns(prices):
    """Rendement par mois civil, en % (le premier et le dernier mois sont partiels)."""
    returns = daily_returns(prices)
    grouped = (1 + returns).groupby(returns.index.to_period("M")).prod()
    return (grouped - 1) * 100

"""Relation à l'indice : toujours calculée sur les rendements, jamais sur les prix."""

from src.config import BENCHMARK


def correlation_matrix(returns):
    """Corrélation de Pearson entre toutes les séries."""
    return returns.corr()


def rolling_correlation(returns, first, second, window=60):
    """Corrélation sur les `window` dernières séances à chaque date."""
    return returns[first].rolling(window).corr(returns[second])


def beta(returns, asset, benchmark=BENCHMARK):
    """Cov(r_action, r_indice) / Var(r_indice)"""
    return returns[asset].cov(returns[benchmark]) / returns[benchmark].var()

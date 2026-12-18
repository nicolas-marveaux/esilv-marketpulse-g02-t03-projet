"""Risque : volatilité, drawdown et ratio de Sharpe."""

import numpy as np

from src.config import RISK_FREE_RATE, TRADING_DAYS


def annualized_volatility(returns):
    """Écart-type des rendements quotidiens x racine(252), en %."""
    return returns.std() * np.sqrt(TRADING_DAYS) * 100


def rolling_volatility(returns, window=20):
    """Même formule, sur les `window` dernières séances à chaque date."""
    return returns.rolling(window).std() * np.sqrt(TRADING_DAYS) * 100


def drawdown(prices):
    """P_t / plus haut atteint jusqu'à t - 1, en %."""
    return (prices / prices.cummax() - 1) * 100


def max_drawdown(prices):
    """La pire baisse depuis un plus haut."""
    return drawdown(prices).min()


def annualized_return(prices):
    """(P_fin / P_0) ^ (252 / n) - 1, en %, avec n le nombre de rendements."""
    periods = len(prices) - 1
    return ((prices.iloc[-1] / prices.iloc[0]) ** (TRADING_DAYS / periods) - 1) * 100


def sharpe_ratio(prices, risk_free=RISK_FREE_RATE):
    """(rendement annualisé - taux sans risque) / volatilité annualisée."""
    volatility = annualized_volatility(prices.pct_change().dropna())
    return (annualized_return(prices) - risk_free) / volatility

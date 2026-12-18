import pandas as pd
import pytest

from src.analytics.risk import (
    annualized_return,
    annualized_volatility,
    drawdown,
    max_drawdown,
    rolling_volatility,
    sharpe_ratio,
)


def test_drawdown_depuis_le_plus_haut():
    prices = pd.Series([100.0, 120.0, 90.0, 130.0])
    assert drawdown(prices).tolist() == pytest.approx([0.0, 0.0, -25.0, 0.0])
    assert max_drawdown(prices) == pytest.approx(-25.0)


def test_volatilite_annualisee():
    returns = pd.Series([0.01, -0.01, 0.01, -0.01])
    assert annualized_volatility(returns) == pytest.approx(18.33, abs=0.01)


def test_volatilite_glissante_attend_20_rendements(prices):
    rolling = rolling_volatility(prices.pct_change().dropna(), window=20)
    assert rolling.iloc[:19].isna().all().all()
    assert rolling.iloc[19:].notna().all().all()


def test_rendement_annualise_sur_252_seances():
    prices = pd.Series([100.0] * 252 + [110.0])
    assert annualized_return(prices) == pytest.approx(10.0)


def test_sharpe_retire_le_taux_sans_risque():
    prices = pd.Series([100.0, 102.0, 101.0, 104.0])
    volatility = annualized_volatility(prices.pct_change().dropna())
    expected = (annualized_return(prices) - 2.0) / volatility
    assert sharpe_ratio(prices, risk_free=2.0) == pytest.approx(expected)

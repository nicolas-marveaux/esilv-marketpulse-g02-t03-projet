import pandas as pd
import pytest

from src.analytics.relation import beta, correlation_matrix, rolling_correlation


def returns():
    market = pd.Series([0.01, -0.02, 0.015, 0.005])
    return pd.DataFrame({"A": 2 * market, "^FCHI": market})


def test_beta_d_un_actif_qui_amplifie_deux_fois_l_indice():
    assert beta(returns(), "A") == pytest.approx(2.0)


def test_correlation_parfaite():
    assert correlation_matrix(returns()).loc["A", "^FCHI"] == pytest.approx(1.0)


def test_correlation_glissante():
    rolling = rolling_correlation(returns(), "A", "^FCHI", window=3)
    assert rolling.iloc[:2].isna().all()
    assert rolling.iloc[-1] == pytest.approx(1.0)

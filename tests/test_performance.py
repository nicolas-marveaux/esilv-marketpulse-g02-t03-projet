import pandas as pd
import pytest

from src.analytics.performance import (
    base_100,
    monthly_returns,
    period_return,
    relative_performance,
)


def small():
    dates = pd.to_datetime(["2026-01-30", "2026-02-02", "2026-02-03"])
    return pd.DataFrame({"A": [100.0, 110.0, 121.0], "^FCHI": [200.0, 200.0, 210.0]}, index=dates)


def test_rendement_sur_la_periode():
    assert period_return(small())["A"] == pytest.approx(21.0)


def test_base_100_commence_a_100():
    assert (base_100(small()).iloc[0] == 100).all()


def test_performance_relative():
    assert relative_performance(small())["A"] == pytest.approx(21.0 - 5.0)


def test_rendements_mensuels():
    assert monthly_returns(small()).loc["2026-02", "A"] == pytest.approx(21.0)

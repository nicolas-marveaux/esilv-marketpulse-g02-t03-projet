"""Données fictives et reproductibles : aucun test n'appelle Yahoo."""

import numpy as np
import pandas as pd
import pytest

from src.config import TICKERS


@pytest.fixture
def prices():
    rng = np.random.default_rng(42)
    dates = pd.bdate_range("2025-01-02", periods=260)
    market = rng.normal(0.0003, 0.009, len(dates))
    bnp = 1.1 * market + rng.normal(0.0002, 0.008, len(dates))
    gle = 1.4 * market + rng.normal(0.0002, 0.014, len(dates))
    returns = np.column_stack([bnp, gle, market])
    return pd.DataFrame(100 * np.cumprod(1 + returns, axis=0), index=dates, columns=TICKERS)

import numpy as np
import pandas as pd
import pytest

from src.data import yahoo_provider
from src.data.yahoo_provider import DataError, clean_closes, download_closes


def test_une_date_avec_valeur_vide_est_retiree(prices):
    prices.iloc[5, 0] = np.nan
    clean = clean_closes(prices)
    assert prices.index[5] not in clean.index
    assert len(clean) == len(prices) - 1


def test_dates_en_double_et_dans_le_desordre(prices):
    messy = pd.concat([prices.iloc[::-1], prices.iloc[[3]]])
    clean = clean_closes(messy)
    assert clean.index.is_unique
    assert clean.index.is_monotonic_increasing


def test_serie_entierement_vide(prices):
    prices["GLE.PA"] = np.nan
    with pytest.raises(DataError, match="GLE.PA"):
        clean_closes(prices)


def test_moins_de_deux_dates(prices):
    with pytest.raises(DataError):
        clean_closes(prices.iloc[:1])


def test_reponse_vide_de_yahoo(monkeypatch):
    monkeypatch.setattr(yahoo_provider.yf, "download", lambda *a, **k: pd.DataFrame())
    with pytest.raises(DataError):
        download_closes()

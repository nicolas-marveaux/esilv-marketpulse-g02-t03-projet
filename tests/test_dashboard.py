import pytest

from src.app import dashboard
from src.config import PERIODS
from src.data.yahoo_provider import DataError


def test_selection_de_la_periode(prices):
    assert len(dashboard.select_period(prices, "1M")) == 22
    assert len(dashboard.select_period(prices, "1A")) == len(prices)


@pytest.mark.parametrize("period", PERIODS)
@pytest.mark.parametrize("tab", ["performance", "risk", "relation"])
def test_chaque_vue_se_construit(prices, period, tab):
    cards, content = dashboard.build_view(prices, period, tab)
    assert len(cards) == 4
    assert content is not None


def test_message_clair_si_yahoo_ne_repond_pas(monkeypatch):
    def fail():
        raise DataError("hors ligne")

    monkeypatch.setattr(dashboard, "load_prices", fail)
    app = dashboard.create_app()
    assert "hors ligne" in str(app.layout)


def test_pas_de_sharpe_sur_une_periode_courte(prices):
    _, content = dashboard.build_view(prices, "1M", "performance")
    assert "Période trop courte" in str(content)


def test_sharpe_affiche_sur_un_an(prices):
    _, content = dashboard.build_view(prices, "1A", "performance")
    assert "Période trop courte" not in str(content)
    assert "Sharpe" in str(content)

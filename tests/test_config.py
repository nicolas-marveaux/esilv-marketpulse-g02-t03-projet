from src.config import ASSETS, BENCHMARK, TICKERS


def test_univers_deux_actifs_et_un_indice():
    assert len(ASSETS) == 2
    assert TICKERS[-1] == BENCHMARK
    assert "AAPL" not in TICKERS

"""Téléchargement et nettoyage des cours (Yahoo Finance)."""

import yfinance as yf

from src.config import HISTORY, INTERVAL, TICKERS


class DataError(ValueError):
    """Données absentes ou inexploitables."""


def download_closes(tickers=TICKERS, period=HISTORY, interval=INTERVAL):
    """Cours de clôture non ajustés des dividendes, une colonne par ticker."""
    try:
        raw = yf.download(
            tickers, period=period, interval=interval, auto_adjust=False, progress=False
        )
    except Exception as error:
        raise DataError(f"Yahoo Finance inaccessible : {error}") from error
    if raw is None or raw.empty:
        raise DataError("Yahoo Finance n'a renvoyé aucune donnée.")
    return raw["Close"]


def clean_closes(closes, tickers=TICKERS):
    """Règle du projet : on garde les seules dates où les 3 séries ont un prix positif."""
    missing = [t for t in tickers if t not in closes.columns or closes[t].isna().all()]
    if missing:
        raise DataError(f"Aucune donnée pour : {', '.join(missing)}")
    clean = closes[tickers]
    clean = clean[~clean.index.duplicated(keep="last")].sort_index()
    clean = clean.dropna()
    clean = clean[(clean > 0).all(axis=1)]
    if len(clean) < 2:
        raise DataError("Moins de 2 dates communes.")
    return clean


def load_prices():
    return clean_closes(download_closes())

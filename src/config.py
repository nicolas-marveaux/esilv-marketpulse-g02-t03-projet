"""Univers de marché et paramètres du projet."""

ASSETS = {"BNP.PA": "BNP Paribas", "GLE.PA": "Société Générale"}
BENCHMARK = "^FCHI"
NAMES = {**ASSETS, BENCHMARK: "CAC 40"}
TICKERS = list(NAMES)
COLORS = {"BNP.PA": "#1D9E75", "GLE.PA": "#D4537E", BENCHMARK: "#888888"}

HISTORY = "1y"
INTERVAL = "1d"
TRADING_DAYS = 252
# Taux sans risque annuel en % : €STR du 24/11/2026 (2,44 %), à actualiser sur le site de la BCE
RISK_FREE_RATE = 2.44
# En dessous d'environ 6 mois, annualiser un rendement n'a pas de sens
SHARPE_MIN_RETURNS = 126
# Nombre de séances affichées par période (None = toute l'année)
PERIODS = {"1M": 22, "3M": 64, "6M": 127, "1A": None}

"""Onglet Risque : drawdown et volatilité glissante."""

from dash import html

from src.analytics.performance import daily_returns
from src.analytics.risk import drawdown, rolling_volatility
from src.app.charts import graph, line_chart


def render(prices, start):
    # Volatilité glissante : calculée sur l'année, puis filtrée pour l'affichage.
    volatility = rolling_volatility(daily_returns(prices)).loc[start:]
    return html.Div(
        [
            graph(line_chart(drawdown(prices.loc[start:]), "Drawdown (%)")),
            graph(line_chart(volatility, "Volatilité annualisée glissante sur 20 jours (%)")),
        ]
    )

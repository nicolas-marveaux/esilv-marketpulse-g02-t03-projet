"""Onglet Performance : base 100, synthèse rendement / risque, rendements mensuels."""

import plotly.graph_objects as go
from dash import html

from src.analytics.performance import base_100, daily_returns, monthly_returns, period_return
from src.analytics.risk import annualized_volatility, max_drawdown, sharpe_ratio
from src.app.charts import graph, line_chart, style_figure, table
from src.config import COLORS, NAMES, SHARPE_MIN_RETURNS, TICKERS


def verdict(sharpe):
    """Phrase qui répond à la question à partir des ratios de Sharpe."""
    if sharpe is None:
        return "Période trop courte pour un ratio de Sharpe : choisir 6M ou 1A."
    if (sharpe < 0).all():
        return (
            "Tous les ratios de Sharpe sont négatifs : aucune série n'a fait mieux que le "
            "taux sans risque, et leur classement ne permet pas de conclure."
        )
    ranking = sharpe.sort_values(ascending=False)
    order = " > ".join(f"{NAMES[t]} ({value:.2f})" for t, value in ranking.items())
    return f"Rendement / risque sur la période (Sharpe) : {order}."


def render(prices, start):
    window = prices.loc[start:]
    returns = period_return(window)
    volatility = annualized_volatility(daily_returns(window))
    worst = max_drawdown(window)
    sharpe = sharpe_ratio(window) if len(window) > SHARPE_MIN_RETURNS else None
    rows = [
        [
            NAMES[t],
            f"{returns[t]:+.2f} %",
            f"{volatility[t]:.1f} %",
            f"{worst[t]:.1f} %",
            "n.s." if sharpe is None else f"{sharpe[t]:.2f}",
        ]
        for t in TICKERS
    ]
    headers = ["Série", "Rendement", "Volatilité annualisée", "Max drawdown", "Sharpe"]
    monthly = monthly_returns(window)
    bars = go.Figure(
        [
            go.Bar(x=monthly.index.astype(str), y=monthly[t], name=NAMES[t], marker_color=COLORS[t])
            for t in TICKERS
        ]
    )
    return html.Div(
        [
            html.P(verdict(sharpe), className="verdict"),
            table(headers, rows),
            graph(line_chart(base_100(window), "Performance en base 100")),
            graph(style_figure(bars, "Rendements mensuels (%)")),
        ]
    )

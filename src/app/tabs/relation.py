"""Onglet Relation au CAC 40 : matrice de corrélation, corrélation glissante, bêta."""

import pandas as pd
import plotly.graph_objects as go
from dash import html

from src.analytics.performance import daily_returns
from src.analytics.relation import beta, correlation_matrix, rolling_correlation
from src.app.charts import graph, line_chart, style_figure, table
from src.config import ASSETS, BENCHMARK, NAMES

PAIRS = [
    ("BNP / SocGen", "BNP.PA", "GLE.PA", "#378ADD"),
    ("BNP / CAC 40", "BNP.PA", BENCHMARK, "#1D9E75"),
    ("SocGen / CAC 40", "GLE.PA", BENCHMARK, "#D4537E"),
]


def render(prices, start):
    window = daily_returns(prices.loc[start:])
    matrix = correlation_matrix(window).rename(index=NAMES, columns=NAMES)
    heatmap = go.Figure(
        go.Heatmap(
            z=matrix.values,
            x=list(matrix.columns),
            y=list(matrix.index),
            zmin=0,
            zmax=1,
            colorscale="Teal",
            text=matrix.round(2).values,
            texttemplate="%{text}",
        )
    )
    heatmap.update_yaxes(autorange="reversed")
    full = daily_returns(prices)
    rolling = pd.DataFrame(
        {label: rolling_correlation(full, a, b) for label, a, b, _ in PAIRS}
    ).loc[start:]
    colors = {label: color for label, _, _, color in PAIRS}
    betas = [[NAMES[t], f"{beta(window, t):.2f}"] for t in ASSETS]
    return html.Div(
        [
            graph(style_figure(heatmap, "Corrélation des rendements quotidiens")),
            graph(line_chart(rolling, "Corrélation glissante sur 60 jours", colors)),
            table(["Banque", "Bêta face au CAC 40"], betas),
        ]
    )

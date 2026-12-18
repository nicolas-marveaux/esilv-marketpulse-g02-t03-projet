"""Briques d'affichage partagées par les trois onglets."""

import plotly.graph_objects as go
from dash import dcc, html

from src.config import COLORS, NAMES


def style_figure(figure, title):
    figure.update_layout(
        title=title,
        template="plotly_white",
        hovermode="x unified",
        margin={"l": 40, "r": 20, "t": 60, "b": 40},
    )
    return figure


def line_chart(frame, title, colors=COLORS):
    """Une courbe par colonne."""
    figure = go.Figure()
    for column in frame.columns:
        figure.add_trace(
            go.Scatter(
                x=frame.index,
                y=frame[column],
                mode="lines",
                name=NAMES.get(column, column),
                line={"color": colors.get(column)},
            )
        )
    return style_figure(figure, title)


def graph(figure):
    return dcc.Graph(figure=figure, config={"displayModeBar": False})


def table(headers, rows):
    return html.Table(
        [
            html.Thead(html.Tr([html.Th(header) for header in headers])),
            html.Tbody([html.Tr([html.Td(cell) for cell in row]) for row in rows]),
        ]
    )

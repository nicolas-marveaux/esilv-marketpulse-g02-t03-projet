"""Dashboard MarketPulse : BNP Paribas et Société Générale face au CAC 40."""

from dash import Dash, Input, Output, dcc, html

from src.analytics.performance import period_return, relative_performance
from src.app.tabs import performance, relation, risk
from src.config import BENCHMARK, COLORS, NAMES, PERIODS, TICKERS
from src.data.yahoo_provider import DataError, load_prices

TITLE = "MarketPulse : banques françaises vs CAC 40"
TABS = {
    "performance": ("Performance", performance),
    "risk": ("Risque", risk),
    "relation": ("Relation au CAC 40", relation),
}


def select_period(prices, period):
    size = PERIODS[period]
    return prices if size is None else prices.tail(size)


def kpi_card(title, value, detail, color):
    return html.Div(
        className="card",
        style={"borderTop": f"3px solid {color}"},
        children=[
            html.Div(title, className="label"),
            html.Div(value, className="value"),
            html.Div(detail, className="label"),
        ],
    )


def kpi_cards(prices):
    returns = period_return(prices)
    relative = relative_performance(prices)
    cards = []
    for ticker in TICKERS:
        if ticker == BENCHMARK:
            detail = "Indice de référence"
        else:
            detail = f"{relative[ticker]:+.2f} pts vs CAC 40"
        cards.append(kpi_card(NAMES[ticker], f"{returns[ticker]:+.2f} %", detail, COLORS[ticker]))
    first, last = prices.index[0], prices.index[-1]
    dates = f"{first:%d/%m/%Y} au {last:%d/%m/%Y}"
    cards.append(kpi_card("Période", f"{len(prices)} dates", dates, "#534AB7"))
    return cards


def build_view(prices, period, tab):
    """Ce que le callback affiche pour une période et un onglet (testable sans navigateur)."""
    start = select_period(prices, period).index[0]
    _, module = TABS[tab]
    # L'onglet reçoit l'année entière : les indicateurs glissants en ont besoin.
    return kpi_cards(prices.loc[start:]), module.render(prices, start)


def create_app(prices=None):
    app = Dash(__name__, title="MarketPulse")
    if prices is None:
        try:
            prices = load_prices()
        except DataError as error:
            app.layout = html.Div(
                className="page",
                children=[
                    html.H1(TITLE),
                    html.Div(f"Données indisponibles. {error}", className="error"),
                ],
            )
            return app

    app.layout = html.Div(
        className="page",
        children=[
            html.H1(TITLE),
            html.P("Yahoo Finance, clôtures non ajustées des dividendes", className="label"),
            dcc.RadioItems(id="period", options=list(PERIODS), value="1A", inline=True),
            html.Div(id="kpis", className="kpis"),
            dcc.Tabs(
                id="tab",
                value="performance",
                children=[dcc.Tab(label=label, value=key) for key, (label, _) in TABS.items()],
            ),
            html.Div(id="content"),
        ],
    )

    @app.callback(
        Output("kpis", "children"),
        Output("content", "children"),
        Input("period", "value"),
        Input("tab", "value"),
    )
    def update(period, tab):
        return build_view(prices, period, tab)

    return app


def main():
    create_app().run(debug=False, host="127.0.0.1", port=8050)


if __name__ == "__main__":
    main()

# MarketPulse : banques françaises vs CAC 40

Dashboard Python et Dash comparant **BNP Paribas** (`BNP.PA`) et **Société Générale** (`GLE.PA`)
au **CAC 40** (`^FCHI`) sur 1 an de clôtures quotidiennes.

## Question financière

Sur 1 an, BNP Paribas a-t-elle offert un meilleur couple rendement / risque que Société Générale,
et les deux banques ont-elles fait mieux que le CAC 40 ?

## Réponse au 18 décembre 2026

| Sur 1 an | BNP Paribas | Société Générale | CAC 40 |
|---|---|---|---|
| Rendement | +14,4 % | -0,8 % | -0,2 % |
| Volatilité annualisée | 27,9 % | 35,5 % | 14,5 % |
| Ratio de Sharpe | 0,42 | -0,09 | -0,18 |

BNP Paribas : oui. Elle a le meilleur rendement pour le risque pris et fait mieux que le CAC 40.
Société Générale : non. Son rendement est inférieur à celui du CAC 40 pour une volatilité plus que
double. Un Sharpe négatif signifie seulement « moins bien que le taux sans risque » : on ne classe
pas deux Sharpe négatifs entre eux.

La réponse dépend de la période : sur 6 mois les trois ratios sont négatifs et ne permettent pas
de classer. Ces chiffres évoluent chaque jour.

## Installation

Python 3.11 ou plus récent.

```bash
python -m pip install -r requirements.txt
```

## Lancer le dashboard

```bash
python -m src.app.dashboard
```

Puis ouvrir http://127.0.0.1:8050 (dans Codespaces, onglet Ports, port 8050).

## Vérifier le projet

```bash
bash scripts/check.sh
```

Lance `ruff check`, `ruff format --check` et `pytest`. Les tests utilisent des données fictives :
ils ne contactent jamais Yahoo Finance.

## Ce que montre le dashboard

| Onglet | Contenu |
|---|---|
| Performance | Rendement, volatilité, max drawdown, Sharpe, base 100, rendements mensuels |
| Risque | Drawdown, volatilité glissante sur 20 jours |
| Relation au CAC 40 | Matrice de corrélation, corrélation glissante sur 60 jours, bêta |

Le sélecteur 1M, 3M, 6M, 1A change la période de toutes les vues.

## Captures

![Onglet Performance](docs/img/performance.png)
![Onglet Risque](docs/img/risque.png)
![Onglet Relation](docs/img/relation.png)

## Organisation du code

```
src/config.py      univers de marché et paramètres
src/data/          téléchargement Yahoo Finance et nettoyage
src/analytics/     calculs (aucun affichage)
src/app/           dashboard Dash (aucun calcul financier)
tests/             tests hors ligne
scripts/check.sh   contrôles identiques à la CI
```

## Formules

| Mesure | Formule |
|---|---|
| Rendement quotidien | r_t = P_t / P_(t-1) - 1 |
| Base 100 | B_t = 100 x P_t / P_0 |
| Performance relative | R_action - R_CAC, en points |
| Volatilité annualisée | écart-type(r) x racine(252) |
| Drawdown | P_t / max(P_s, s <= t) - 1 |
| Ratio de Sharpe | (rendement annualisé - taux sans risque) / volatilité annualisée |
| Rendement annualisé | (P_fin / P_0) ^ (252 / n) - 1 |
| Corrélation | Cov(r_a, r_b) / (sigma_a x sigma_b) |
| Bêta | Cov(r_action, r_CAC) / Var(r_CAC) |

## Limites

- Yahoo Finance est une source non officielle qui peut être indisponible ou corriger ses données.
- Les clôtures ne sont pas ajustées des dividendes, pour rester comparables au CAC 40, indice de prix.
  La performance totale des deux banques est donc sous-estimée.
- Une date incomplète est retirée : le rendement suivant couvre alors deux séances.
- Pendant la séance, le dernier point est un cours provisoire.
- Sur 1 mois, corrélation et bêta reposent sur une vingtaine de rendements : ils sont peu fiables.
- Le taux sans risque est constant : €STR du 24 novembre 2026 (2,44 %).
- Le Sharpe n'est pas affiché en 1M et 3M : annualiser une période aussi courte n'a pas de sens.
- Une corrélation n'est pas un lien de cause à effet, et un an de données ne prédit rien.

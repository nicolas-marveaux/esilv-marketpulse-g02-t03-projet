# PROJECT_SCOPE

## 1. Équipe

| Membre | GitHub | Rôle principal |
|---|---|---|
| Nicolas Marveaux | `nicolas-marveaux` | Chef d'équipe, dépôt, CI, relation à l'indice, version |
| Kelyan Louvet | `zentail0212` | Données, analyse du risque, README |
| Baptiste Palasi | `BaptistePalasi` | Cadrage, analyse de performance, structure du dashboard |

Dépôt : `nicolas-marveaux/esilv-marketpulse-g02-t03-projet`.

## 2. Question financière

Sur 1 an, BNP Paribas a-t-elle offert un meilleur couple rendement / risque que Société Générale,
et les deux banques ont-elles fait mieux que le CAC 40 ?

Le couple rendement / risque est mesuré par le ratio de Sharpe. Les deux banques exercent le même
métier avec des activités de marché importantes, mais avec des tailles différentes. Hypothèse à vérifier : Société Générale est plus volatile que BNP Paribas.
Le CAC 40 sert de référence car les deux titres sont cotés à Paris, en euros, et en font partie.

## 3. Univers de marché

| Ticker | Nom | Type |
|---|---|---|
| BNP.PA | BNP Paribas | Action |
| GLE.PA | Société Générale | Action |
| ^FCHI | CAC 40 | Indice de référence |

Source : Yahoo Finance, via la bibliothèque yfinance.

## 4. Définition des données

- Période : 1 an glissant.
- Fréquence : quotidienne.
- Prix : clôture non ajustée des dividendes (le CAC 40 est un indice de prix).
- Valeurs manquantes : on conserve les seules dates où les 3 séries ont un prix positif.
  Aucune valeur n'est inventée ni interpolée.
- Dates en double : la dernière ligne est conservée.
- Refus avec message d'erreur : réponse vide, série entièrement vide, moins de 2 dates communes.

## 5. Dashboard

- KPI : performance de chaque série, performance relative au CAC 40, période.
- Onglet Performance : réponse à la question, tableau avec Sharpe, base 100, rendements mensuels.
- Onglet Risque : drawdown, volatilité glissante sur 20 jours.
- Onglet Relation : matrice de corrélation, corrélation glissante sur 60 jours, bêta.
- Interaction : période 1M, 3M, 6M ou 1A.

## 6. Backlog

| Issue | Sujet | Critère d'acceptation | Responsable | Relecteur |
|---|---|---|---|---|
| #1 | Structure et CI | La CI passe sur une Pull Request | Nicolas | Baptiste |
| #2 | PROJECT_SCOPE | Les 7 sections sont remplies | Baptiste | Nicolas |
| #3 | Données | 3 séries alignées, cas invalides testés | Kelyan | Baptiste |
| #4 | Performance | Base 100 à 100, rendements testés | Baptiste | Kelyan |
| #5 | Risque | Volatilité, drawdown et Sharpe testés | Kelyan | Nicolas |
| #6 | Relation | Corrélation et bêta testés | Nicolas | Kelyan |
| #7 | Dashboard et onglet Performance | KPI, période, erreur affichée | Baptiste | Nicolas |
| #8 | Onglet Risque | 2 graphiques qui suivent la période | Kelyan | Baptiste |
| #9 | Onglet Relation | Matrice, corrélation, bêta | Nicolas | Kelyan |
| #10 | README et captures | Installation réussie sur un clone propre | Kelyan | Nicolas |
| #11 | Version v1.0.0, preuves et démo | Tag poussé, CI verte, démo répétée | Nicolas | Baptiste |

## 7. Exécution et risques

- Installation : `python -m pip install -r requirements.txt`.
- Lancement : `python -m src.app.dashboard`.
- Tests : `bash scripts/check.sh`.
- Dépendances : dash, plotly, yfinance, pandas, pytest, ruff (versions fixées).
- Risque : Yahoo Finance indisponible. Le dashboard affiche une erreur claire et les tests
  restent exécutables hors ligne.
- Limites : source Yahoo Finance non officielle ; dividendes exclus, donc performance totale des banques
  sous-estimée ; un an d'historique ; taux sans risque constant (€STR) ; Sharpe non affiché en 1M et 3M ;
  dernier cours provisoire pendant la séance ; une corrélation n'est pas un lien de cause à effet.

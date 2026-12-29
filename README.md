# MarketPulse

**Sur un an, Microsoft et Eli Lilly ont-elles battu le S&P 500, et laquelle a le plus
surperformé ?** MarketPulse télécharge les cours, compare les trois séries et affiche le
résultat dans un dashboard Dash.

Projet final Python / Git / Linux, ESILV A4, IF4, groupe 3.

| Rôle | Nom | Ticker du projet | Symbole Yahoo |
|---|---|---|---|
| Indice | S&P 500 | `SP500` | `^GSPC` |
| Instrument A | Microsoft Corp. | `MSFT` | `MSFT` |
| Instrument B | Eli Lilly and Co. | `LLY` | `LLY` |

## Installation

Il faut Python 3.12 ou plus récent et un terminal Linux (Codespaces convient). Aucun
identifiant n'est nécessaire.

```bash
git clone https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3.git
cd Final_Project_Python_Git_Linux_IF4_grp3
bash scripts/setup.sh
```

## Lancement

```bash
bash scripts/run_app.sh           # cours Yahoo Finance, avec internet
bash scripts/run_app.sh sample    # échantillon enregistré, sans internet
```

Ouvrir ensuite <http://127.0.0.1:8050>. Dans un Codespace, ouvrir le port 8050 depuis
l'onglet « Ports ». Si ce port est déjà pris : `PORT=8060 bash scripts/run_app.sh`.

Le dashboard affiche :

- le rendement total de chaque série et son écart avec l'indice, en points de pourcentage ;
- les trois courbes, en base 100 ou en rendements journaliers, au choix ;
- la période, la fréquence et la source des données (LIVE ou échantillon).

Si les données sont indisponibles, un message explique le problème.

## Télécharger les cours

```bash
bash scripts/fetch_data.sh        # un an de cours dans data/prices.csv
```

## Vérifications

```bash
source .venv/bin/activate
ruff check .
ruff format --check .
pytest -q
```

GitHub Actions lance les mêmes contrôles sur chaque Pull Request. Les tests n'utilisent
pas Yahoo.

## Organisation du code

| Dossier | Contenu |
|---|---|
| `src/data/` | téléchargement, lecture de l'échantillon et nettoyage |
| `src/analytics/` | alignement des dates, rendements, base 100 et comparaison |
| `src/app/` | dashboard Dash, sans calcul financier |
| `data/sample/` | échantillon de cours pour le mode hors ligne |
| `scripts/` | installation, lancement, téléchargement et numéro de version |
| `tests/` | tests automatisés |

## Documentation

- [Cahier des charges](docs/PROJECT_SCOPE.md)
- [Contrats d'interface](docs/CONTRACTS.md)
- [Sources de données](docs/DATA_SOURCES.md)
- [Calculs financiers](docs/ANALYTICS.md)
- [Dashboard et CI](docs/DASHBOARD.md)

## Limites connues

- `^GSPC` ne compte pas les dividendes, alors que les cours ajustés de MSFT et LLY les
  comptent : la comparaison avantage un peu les deux actions.
- `yfinance` n'est pas un service officiel de Yahoo et peut être bloqué ou changer.
- L'échantillon s'arrête au 24/12/2026. Le dashboard affiche l'année qui précède la date
  du jour, donc le mode `sample` couvre une période de plus en plus courte avec le temps.
- Les cours sont chargés au démarrage : il faut relancer l'application pour les actualiser.

## Contributions

| Membre | Rôle | Pull Requests | Reviews |
|---|---|---|---|
| Alexandre ([@AlexAsh12](https://github.com/AlexAsh12)) | Lead du dépôt | [16][p16], [23][p23] | [5][p5], [6][p6], [7][p7], [8][p8] |
| Rémi ([@Remi2Vini](https://github.com/Remi2Vini)) | Données | [10][p10], [12][p12], [14][p14] | [16][p16], [23][p23] |
| Raphaël ([@wh1t3r0s3-12](https://github.com/wh1t3r0s3-12)) | Analytics | [1][p1], [2][p2], [3][p3], [4][p4] | [10][p10], [12][p12], [14][p14] |
| Thibaud ([@Lokaatme](https://github.com/Lokaatme)) | Dashboard et CI | [5][p5], [6][p6], [7][p7], [8][p8] | [1][p1], [2][p2], [3][p3], [4][p4] |

[p1]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/1
[p2]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/2
[p3]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/3
[p4]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/4
[p5]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/5
[p6]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/6
[p7]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/7
[p8]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/8
[p10]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/10
[p12]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/12
[p14]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/14
[p16]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/16
[p23]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/23

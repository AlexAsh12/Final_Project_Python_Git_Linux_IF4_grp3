# Cahier des charges : MarketPulse

| | |
|---|---|
| Groupe | IF4, groupe 3 |
| Dépôt | <https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3> |
| Référent | Alexandre (@AlexAsh12) |
| Version | 28/12/2026 |
| Validation par l'intervenant | univers validé |

## Équipe

| Membre | Rôle | Dossiers | Relu par |
|---|---|---|---|
| Alexandre (@AlexAsh12) | Lead du dépôt | configuration, README, cadrage | Rémi |
| Rémi (@Remi2Vini) | Données | `src/data/`, `data/sample/` | Raphaël |
| Raphaël (@wh1t3r0s3-12) | Analytics | `src/analytics/` | Thibaud |
| Thibaud (@Lokaatme) | Dashboard et CI | `src/app/`, `.github/workflows/` | Alexandre |

## Question financière

**Sur un an, une valeur technologique (Microsoft) et une valeur de santé (Eli Lilly)
ont-elles battu le marché américain, et laquelle a le plus surperformé ?**

Public visé : un lecteur qui connaît les bases des marchés et veut comparer deux
actions à leur indice sans refaire les calculs.

## Univers

| Rôle | Nom | Ticker du projet | Symbole Yahoo | Cotation |
|---|---|---|---|---|
| Indice | S&P 500 | `SP500` | `^GSPC` | indice américain |
| Instrument A | Microsoft Corp. | `MSFT` | `MSFT` | NASDAQ |
| Instrument B | Eli Lilly and Co. | `LLY` | `LLY` | NYSE |

- **Univers cohérent** : les deux actions sont membres du S&P 500, cotées en dollars
  et suivent le même calendrier de bourse.
- **Comparaison utile** : la technologie et la santé dépendent de facteurs différents.
- **Règle respectée** : Apple, exclu par la consigne, n'est pas utilisé.
- **Source** : Yahoo Finance avec `yfinance`, accessible sans identifiants.

## Données et hypothèses

- **Période** : un an glissant, identique pour les trois séries.
- **Fréquence** : journalière.
- **Prix** : clôture ajustée des dividendes et des divisions d'actions.
- **Dates** : seules les dates communes aux trois séries sont gardées. Les jours non
  cotés et les valeurs manquantes ne sont pas remplis, et les dates retirées sont signalées.
- **Hors ligne** : un échantillon enregistré sert aux tests et au mode `sample`. Il
  n'est jamais présenté comme des données LIVE.
- **Limite** : `^GSPC` ne compte pas les dividendes, alors que les cours ajustés des
  deux actions les comptent. La comparaison avantage donc un peu les actions.

## Indicateurs

| Indicateur | Formule | Unité |
|---|---|---|
| Rendement journalier | `(C_t / C_{t-1} − 1) × 100` | % |
| Rendement total | `(C_fin / C_début − 1) × 100` | % |
| Base 100 | `C_t / C_début × 100` | indice |
| Écart avec l'indice | `R_instrument − R_SP500` | points de pourcentage |

En bonus : volatilité annualisée, drawdown maximal et corrélation MSFT/LLY.

## Dashboard

```
+--------------------------------------------------------------+
| MarketPulse                               [source des données]|
| Période · fréquence · nombre de dates communes               |
+--------------------------------------------------------------+
| Avertissements éventuels (dates retirées)                    |
+--------------------+--------------------+--------------------+
| S&P 500            | MSFT               | LLY                |
| rendement total    | rendement total    | rendement total    |
| référence          | écart avec l'indice| écart avec l'indice|
+--------------------+--------------------+--------------------+
| Affichage : (•) base 100   ( ) rendements journaliers        |
|                                                              |
| Graphique : trois courbes, SP500, MSFT et LLY                |
+--------------------------------------------------------------+
```

- **Interaction minimum** : choix de la métrique affichée.
- **Erreurs** : un message clair remplace la page si les données sont indisponibles.

## Architecture

`src/data` charge les cours, `src/analytics` calcule, `src/app` affiche. Les échanges
entre ces parties sont fixés dans [CONTRACTS.md](CONTRACTS.md).

## Backlog

Chaque tâche suit le parcours Issue → branche → PR → revue → merge.

| Tâche | Critère d'acceptation | Développeur | Reviewer | Suivi |
|---|---|---|---|---|
| Cadrage, contrats et squelette | `setup.sh` puis `pytest -q` réussissent sur un clone propre | Alexandre | Rémi | [Issue 15][i15], [PR 16][p16] |
| CI lint et tests | jobs verts, sans appel à Yahoo | Thibaud | Alexandre | [Issue 17][i17], [PR 6][p6] |
| Univers et source Yahoo | trois séries sur un an au format du contrat 1 | Rémi | Raphaël | [Issue 9][i9], [PR 10][p10] |
| Données hors ligne et qualité | `sample` marche sans réseau ; doublons, NaN et dates manquantes testés | Rémi | Raphaël | [Issue 11][i11], [PR 12][p12] |
| Script de téléchargement | un CSV d'un an est créé dans `data/` | Rémi | Raphaël | [Issue 13][i13], [PR 14][p14] |
| Alignement, rendements, base 100 | dates communes seulement, base 100 qui démarre à 100 | Raphaël | Thibaud | [Issue 24][i24], [PR 1][p1] |
| Comparaison et snapshot | dictionnaire conforme au contrat 2 | Raphaël | Thibaud | [Issue 25][i25], [PR 2][p2] |
| Indicateurs de risque (bonus) | trois indicateurs testés | Raphaël | Thibaud | [Issue 26][i26], [PR 3][p3] |
| Documentation analytics | formules, hypothèses et limites décrites | Raphaël | Thibaud | [Issue 25][i25], [PR 4][p4] |
| Mise en page et graphique | trois courbes, période, source et unités affichées | Thibaud | Alexandre | [Issue 18][i18], [PR 5][p5] |
| KPI, interaction et erreurs | un contrôle au moins, message si données absentes | Thibaud | Alexandre | [Issue 19][i19], [PR 7][p7] |
| Release automatique | tag SemVer après un merge dans `main` | Thibaud | Alexandre | [Issue 20][i20], [PR 8][p8] |
| Lancement et README complet | un tiers clone, installe et voit le dashboard | Alexandre | Rémi | [Issue 21][i21], [PR 23][p23] |
| Clone propre et remise | toutes les vérifications passent, tag de remise posé | Alexandre | Rémi | [Issue 22][i22] |

## Installation et tests

```bash
bash scripts/setup.sh
source .venv/bin/activate
pytest -q
```

Pour lancer le dashboard : `bash scripts/run_app.sh`, ou `bash scripts/run_app.sh sample`
sans internet.

## Risques

| Risque | Réponse |
|---|---|
| Yahoo bloqué ou modifié | mode `sample` et message d'erreur explicite |
| Échantillon trop ancien | date de fin documentée, procédure pour le refaire |
| Dates différentes entre les séries | alignement sur les dates communes, avec avertissement |

## Hors périmètre

Bloomberg, déploiement en ligne, conteneurs, base de données, prévision de cours et
conseil en investissement.

[i9]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/issues/9
[i11]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/issues/11
[i13]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/issues/13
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
[i15]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/issues/15
[i17]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/issues/17
[i18]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/issues/18
[i19]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/issues/19
[i20]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/issues/20
[i21]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/issues/21
[i22]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/issues/22
[p16]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/16
[p23]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/pull/23
[i24]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/issues/24
[i25]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/issues/25
[i26]: https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3/issues/26

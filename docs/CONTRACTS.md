# Contrats d'interface

Ces contrats fixent ce que chaque partie du projet fournit à la suivante. Toute
modification passe par une PR relue par le producteur et le consommateur.

## Contrat 1 : Data → Analytics

Rémi produit, Raphaël consomme.

```python
# src/data/loader.py
def load_prices(
    tickers: list[str], start: str, end: str, source: str = "yahoo"
) -> pd.DataFrame: ...
```

- `source="yahoo"` : téléchargement. `source="sample"` : CSV hors ligne.
- `start` et `end` au format `AAAA-MM-JJ`. **`end` n'est pas compris**, comme dans `yfinance`.

| Colonne | Type | Règle |
|---|---|---|
| `date` | `datetime64[ns]` | sans heure ni fuseau |
| `ticker` | `str` | `SP500`, `MSFT` ou `LLY` (jamais `^GSPC`) |
| `close` | `float` | clôture ajustée |
| `source` | `str` | `"yahoo"` ou `"sample"` |

- Format long : une ligne par date et par ticker, triée par `ticker` puis `date`.
- Ni doublon ni NaN. Les jours non cotés sont absents, jamais remplis.
- Données indisponibles : `DataUnavailableError(message)`.
- Source ou ticker inconnu : `ValueError`.

## Contrat 2 : Analytics → App

Raphaël produit, Thibaud consomme.

```python
# src/analytics/snapshot.py
def build_snapshot(
    prices: pd.DataFrame,
    benchmark: str = "SP500",
    instruments: tuple[str, str] = ("MSFT", "LLY"),
) -> dict: ...
```

Les valeurs ci-dessous illustrent le format, ce ne sont pas des résultats.

```python
{
    "benchmark": "SP500",
    "instruments": ["MSFT", "LLY"],
    "source": "yahoo",
    "start": "2025-12-19",  # première date commune
    "end": "2026-12-18",  # dernière date commune, comprise
    "frequency": "daily",
    "n_common_dates": 250,
    "dropped_dates": {"SP500": 0, "MSFT": 1, "LLY": 0},
    "base_100": DataFrame,  # index date, une colonne par ticker, 1re ligne = 100
    "daily_returns": DataFrame,  # en %, sans la première date
    "kpi": {
        "SP500": {"total_return_pct": 10.0, "relative_vs_benchmark_pp": 0.0},
        "MSFT": {"total_return_pct": 12.0, "relative_vs_benchmark_pp": 2.0},
        "LLY": {"total_return_pct": 7.0, "relative_vs_benchmark_pp": -3.0},
    },
    "warnings": ["MSFT: 1 date(s) removed during alignment"],
}
```

- `total_return_pct` est en %, `relative_vs_benchmark_pp` en points de pourcentage.
- Série manquante ou aucune date commune : `ValueError`.
- Le dashboard ne fait aucun calcul financier : il affiche le snapshot.

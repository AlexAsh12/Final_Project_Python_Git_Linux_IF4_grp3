# Sources de données

## Séries utilisées

| Ticker du projet | Nom | Symbole Yahoo |
|---|---|---|
| `SP500` | S&P 500 | `^GSPC` |
| `MSFT` | Microsoft | `MSFT` |
| `LLY` | Eli Lilly | `LLY` |

Les cours sont journaliers, sur un an. On utilise la clôture ajustée, qui tient
compte des dividendes et des divisions d'actions.

## Deux sources possibles

- `source="yahoo"` : téléchargement avec la bibliothèque `yfinance`. Il faut internet.
- `source="sample"` : lecture de `data/sample/prices.csv`, sans internet. Ce sont de
  vrais cours Yahoo enregistrés le 28/12/2026, mais ce ne sont pas des données LIVE.

La colonne `source` indique toujours d'où viennent les données.

## Règles de nettoyage

- Les jours sans cours (week-ends, jours fériés, NaN) sont absents. On ne les remplit
  pas, pour ne pas inventer de prix.
- Les doublons (même date et même ticker) sont retirés.
- La date de fin n'est pas comprise, comme dans `yfinance`.
- Si une série manque, `load_prices` lève `DataUnavailableError`.

## Refaire le fichier sample

Depuis la racine du projet, avec internet :

```bash
mkdir -p data/sample
python -c "from src.data.loader import load_prices; load_prices(['SP500', 'MSFT', 'LLY'], '2025-12-28', '2026-12-28')[['date', 'ticker', 'close']].to_csv('data/sample/prices.csv', index=False)"
```

## Limites

- `^GSPC` ne compte pas les dividendes, alors que les cours ajustés de MSFT et LLY les
  comptent. La comparaison avantage donc un peu les deux actions.
- `yfinance` n'est pas un service officiel de Yahoo : il peut être bloqué ou changer.
- Les cours ajustés passés peuvent changer après un nouveau dividende.
- Le fichier sample s'arrête au 24/12/2026. Il faudra le refaire pour une période
  plus récente.

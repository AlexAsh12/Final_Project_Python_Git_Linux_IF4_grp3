from pathlib import Path

import pandas as pd

from src.data.normalize import DataUnavailableError

FICHIER = Path("data/sample/prices.csv")


def lire_sample(tickers, debut, fin):
    if not FICHIER.exists():
        raise DataUnavailableError(f"Fichier introuvable : {FICHIER}")

    tableau = pd.read_csv(FICHIER, parse_dates=["date"])
    tableau = tableau[tableau["ticker"].isin(tickers)]
    # fin non comprise, comme avec Yahoo
    return tableau[(tableau["date"] >= debut) & (tableau["date"] < fin)]

import pandas as pd

from src.data.normalize import DataUnavailableError, nettoyer
from src.data.sample_source import lire_sample
from src.data.yahoo_source import telecharger


def load_prices(
    tickers: list[str], start: str, end: str, source: str = "yahoo"
) -> pd.DataFrame:
    """Renvoie les cours ajustés des tickers entre start et end (end non compris)."""
    if source == "yahoo":
        tableau = telecharger(tickers, start, end)
    elif source == "sample":
        tableau = lire_sample(tickers, start, end)
    else:
        raise ValueError(f"Source inconnue : {source}")

    prix = nettoyer(tableau, source)

    for ticker in tickers:
        if ticker not in prix["ticker"].values:
            raise DataUnavailableError(f"Aucun cours pour {ticker}")
    return prix

import pandas as pd
import yfinance as yf

from src.data.normalize import DataUnavailableError
from src.data.universe import symbole_yahoo


def telecharger(tickers, debut, fin):
    morceaux = []
    for ticker in tickers:
        symbole = symbole_yahoo(ticker)
        try:
            # auto_adjust=True : cours de clôture ajusté
            donnees = yf.Ticker(symbole).history(start=debut, end=fin, auto_adjust=True)
        except Exception as erreur:
            raise DataUnavailableError(f"Erreur Yahoo : {erreur}") from erreur

        if donnees.empty:
            raise DataUnavailableError(f"Pas de données Yahoo pour {ticker}")

        cours = pd.DataFrame()
        cours["date"] = donnees.index.tz_localize(None)
        cours["ticker"] = ticker
        cours["close"] = donnees["Close"].values
        morceaux.append(cours)

    return pd.concat(morceaux)

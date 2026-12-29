import pandas as pd


class DataUnavailableError(Exception):
    pass


def nettoyer(tableau, source):
    tableau = tableau.copy()
    tableau["date"] = pd.to_datetime(tableau["date"]).astype("datetime64[ns]")
    tableau["close"] = tableau["close"].astype(float)
    tableau["source"] = source

    # on enlève les jours sans cours au lieu de les remplir
    tableau = tableau.dropna()
    tableau = tableau.drop_duplicates(subset=["date", "ticker"])
    tableau = tableau.sort_values(["ticker", "date"]).reset_index(drop=True)
    return tableau[["date", "ticker", "close", "source"]]

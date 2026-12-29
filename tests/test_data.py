import pandas as pd
import pytest

from src.data import loader, yahoo_source
from src.data.loader import load_prices
from src.data.normalize import DataUnavailableError, nettoyer
from src.data.universe import symbole_yahoo

TICKERS = ["SP500", "MSFT", "LLY"]
DEBUT = "2025-12-28"
FIN = "2026-12-28"


def faux_tableau():
    # écrit dans le désordre, avec un doublon (5 janvier) et un NaN (6 janvier)
    return pd.DataFrame(
        {
            "date": ["2026-01-07", "2026-01-05", "2026-01-05", "2026-01-06"],
            "ticker": ["MSFT", "MSFT", "MSFT", "MSFT"],
            "close": [103.0, 100.0, 100.0, None],
        }
    )


def test_symbole_yahoo():
    assert symbole_yahoo("SP500") == "^GSPC"
    with pytest.raises(ValueError):
        symbole_yahoo("AAPL")


def test_doublons_retires():
    prix = nettoyer(faux_tableau(), "sample")
    assert not prix.duplicated(["date", "ticker"]).any()


def test_nan_retires_et_pas_remplis():
    prix = nettoyer(faux_tableau(), "sample")
    assert list(prix["close"]) == [100.0, 103.0]
    assert pd.Timestamp("2026-01-06") not in list(prix["date"])


def test_format_du_contrat():
    prix = nettoyer(faux_tableau(), "sample")
    assert list(prix.columns) == ["date", "ticker", "close", "source"]
    assert prix["date"].dtype == "datetime64[ns]"
    assert prix["close"].dtype == float


def test_sample_sans_reseau(monkeypatch):
    def interdit(*args):
        raise AssertionError("Yahoo ne doit pas être appelé")

    monkeypatch.setattr(loader, "telecharger", interdit)
    prix = load_prices(TICKERS, DEBUT, FIN, source="sample")

    assert set(prix["ticker"]) == set(TICKERS)
    assert set(prix["source"]) == {"sample"}
    assert (prix.groupby("ticker").size() > 200).all()


def test_date_de_fin_non_comprise():
    prix = load_prices(["MSFT"], "2026-01-05", "2026-01-07", source="sample")
    assert prix["date"].min() == pd.Timestamp("2026-01-05")
    assert prix["date"].max() == pd.Timestamp("2026-01-06")


def test_periode_sans_donnees():
    with pytest.raises(DataUnavailableError):
        load_prices(TICKERS, "1990-01-01", "1990-02-01", source="sample")


def test_source_inconnue():
    with pytest.raises(ValueError):
        load_prices(TICKERS, DEBUT, FIN, source="bloomberg")


def test_yahoo_ne_repond_pas(monkeypatch):
    class FauxTicker:
        def __init__(self, symbole):
            pass

        def history(self, **options):
            return pd.DataFrame()

    monkeypatch.setattr(yahoo_source.yf, "Ticker", FauxTicker)
    with pytest.raises(DataUnavailableError):
        load_prices(TICKERS, DEBUT, FIN)

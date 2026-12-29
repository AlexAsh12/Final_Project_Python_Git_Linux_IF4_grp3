import math

import pandas as pd
import pytest

from src.analytics.metrics import annualized_volatility, correlation, max_drawdown


def test_annualized_volatility_known_value():
    returns = pd.DataFrame({"MSFT": [1.0, -1.0, 1.0, -1.0]})
    expected = pd.Series([1.0, -1.0, 1.0, -1.0]).std(ddof=1) * math.sqrt(252)
    assert annualized_volatility(returns)["MSFT"] == pytest.approx(expected)


def test_annualized_volatility_constant_returns_is_zero():
    returns = pd.DataFrame({"LLY": [0.5, 0.5, 0.5]})
    assert annualized_volatility(returns)["LLY"] == pytest.approx(0.0)


def test_max_drawdown_known_value():
    base = pd.DataFrame({"MSFT": [100.0, 120.0, 90.0, 110.0]})
    assert max_drawdown(base)["MSFT"] == pytest.approx(-25.0)


def test_max_drawdown_increasing_series_is_zero():
    base = pd.DataFrame({"LLY": [100.0, 101.0, 105.0]})
    assert max_drawdown(base)["LLY"] == pytest.approx(0.0)


def test_correlation_opposite_series_is_minus_one():
    returns = pd.DataFrame({"MSFT": [1.0, 2.0, 3.0], "LLY": [3.0, 2.0, 1.0]})
    assert correlation(returns) == pytest.approx(-1.0)


def test_volatility_needs_two_returns():
    with pytest.raises(ValueError):
        annualized_volatility(pd.DataFrame({"MSFT": [1.0]}))

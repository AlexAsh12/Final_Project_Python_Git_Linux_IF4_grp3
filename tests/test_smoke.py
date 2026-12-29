import importlib

import pytest


@pytest.mark.parametrize("paquet", ["src.data", "src.analytics", "src.app"])
def test_import_paquet(paquet):
    assert importlib.import_module(paquet)

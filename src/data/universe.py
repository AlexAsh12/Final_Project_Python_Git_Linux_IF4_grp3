# nom utilisé dans le projet -> symbole Yahoo
SYMBOLES = {"SP500": "^GSPC", "MSFT": "MSFT", "LLY": "LLY"}


def symbole_yahoo(ticker):
    if ticker not in SYMBOLES:
        raise ValueError(f"Ticker inconnu : {ticker}")
    return SYMBOLES[ticker]

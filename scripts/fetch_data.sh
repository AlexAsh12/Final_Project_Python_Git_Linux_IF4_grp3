#!/usr/bin/env bash
# Télécharge un an de cours Yahoo dans data/prices.csv
set -euo pipefail

# on se place à la racine du projet
cd "$(dirname "$0")/.."

if [ -f .venv/bin/activate ]; then
    source .venv/bin/activate
fi

mkdir -p data

# dates calculées en Python car la commande date est différente sur Mac et Linux
python3 - <<'PYTHON'
import sys
from datetime import date, timedelta

from src.data.loader import DataUnavailableError, load_prices

fin = date.today()
debut = fin - timedelta(days=365)

try:
    prix = load_prices(["SP500", "MSFT", "LLY"], str(debut), str(fin))
except DataUnavailableError as erreur:
    sys.exit(f"Echec du téléchargement : {erreur}")

prix.to_csv("data/prices.csv", index=False)
print(f"{len(prix)} lignes enregistrées dans data/prices.csv")
PYTHON

#!/usr/bin/env bash
# Crée l'environnement virtuel .venv et installe les dépendances
set -euo pipefail

# on se place à la racine du projet
cd "$(dirname "$0")/.."

# PYTHON permet de choisir un autre interpréteur : PYTHON=python3.12 bash scripts/setup.sh
PYTHON="${PYTHON:-python3}"

if ! "$PYTHON" -c 'import sys; sys.exit(sys.version_info < (3, 12))'; then
    echo "Python 3.12 ou plus récent est nécessaire (commande utilisée : $PYTHON)" >&2
    exit 1
fi

"$PYTHON" -m venv .venv

if [ -f .venv/bin/activate ]; then
    activation=".venv/bin/activate"
else
    activation=".venv/Scripts/activate" # Git Bash sous Windows
fi
source "$activation"

python -m pip install --quiet --upgrade pip
python -m pip install --quiet -r requirements.txt

echo "Installation terminée. Pour activer l'environnement : source $activation"

#!/usr/bin/env bash
# Lance le dashboard : bash scripts/run_app.sh [yahoo|sample]
set -euo pipefail

# on se place à la racine du projet
cd "$(dirname "$0")/.."

export MARKETPULSE_SOURCE="${1:-${MARKETPULSE_SOURCE:-yahoo}}"
export PORT="${PORT:-8050}"

case "$MARKETPULSE_SOURCE" in
    yahoo | sample) ;;
    *)
        echo "Source inconnue : $MARKETPULSE_SOURCE (choix : yahoo ou sample)" >&2
        exit 1
        ;;
esac

if [ -f .venv/bin/activate ]; then
    source .venv/bin/activate
elif [ -f .venv/Scripts/activate ]; then
    source .venv/Scripts/activate # Git Bash sous Windows
else
    echo "Environnement absent : lancer d'abord bash scripts/setup.sh" >&2
    exit 1
fi

echo "Source : $MARKETPULSE_SOURCE. Dashboard : http://127.0.0.1:$PORT (Ctrl+C pour arrêter)"
exec python -m src.app.dashboard

# Dashboard — MarketPulse UI & CI

Module: `src/app/`, `.github/workflows/`, `scripts/next_version.sh`.
Owner: Thibaud (`@Lokaatme`).
Input: the contract-2 snapshot returned by `src.analytics.snapshot.build_snapshot`.

> **Design rule**: the dashboard performs **no financial calculation**. It only formats
> and displays values produced by `src/analytics/`.

## Files

| File | Responsibility |
|---|---|
| `src/app/figures.py` | Plotly figure builders (`base_100`, `daily_returns`, empty state) |
| `src/app/layout.py` | Header, source badge (`LIVE` vs `OFFLINE`), warnings banner, KPI cards, chart & footer |
| `src/app/callbacks.py` | Interactive callback switching between Base 100 and Daily returns (%) |
| `src/app/dashboard.py` | `create_app`, `load_default_snapshot`, `server` export for Gunicorn |
| `tests/test_app.py` | Offline unit tests using a hand-written contract-2 snapshot |
| `.github/workflows/ci.yml` | Lint (`ruff`) and offline tests (`pytest -q`) on every push/PR |
| `.github/workflows/release.yml` | Automatic SemVer GitHub release on push to `main` |
| `scripts/next_version.sh` | Computes the next `vMAJOR.MINOR.PATCH` tag from Conventional Commits |

## Displayed elements

- **Instruments**: `SP500` (S&P 500), `MSFT` (Microsoft Corp.), `LLY` (Eli Lilly and Co.)
- **Metadata**: start/end period, frequency (`daily`), common dates count, adjusted close
- **Source badge**: clearly distinguishes `yahoo` (`LIVE — Yahoo Finance`) from `sample`
  (`OFFLINE — Sample CSV (not live)`) so sample data is never mistaken for live data
- **KPI cards**: total return (`%`) and relative performance vs `SP500` in **percentage points (`pp`)**
- **Interactive control**: radio button switching between **Base 100 (cumulative)** and
  **Daily returns (%)**
- **Warnings & errors**: alignment warnings displayed in a yellow banner; missing or failed data
  displays a clear error screen instead of crashing

## Running locally

```bash
# Default (Yahoo Finance, fallback error screen if unreachable)
python -m src.app.dashboard

# Force offline sample CSV
MARKETPULSE_SOURCE=sample python -m src.app.dashboard
```

With Gunicorn (production / Linux):

```bash
gunicorn --bind 0.0.0.0:8050 --workers 2 src.app.dashboard:server
```

## CI / Release

- **`ci.yml`** runs `ruff check .`, `ruff format --check .`, and then `pytest -q` (offline).
- **`release.yml`** runs on `main` after a merged PR and tags a new SemVer release based on the
  Conventional Commit prefix (`fix:` → PATCH, `feat:` → MINOR, `feat!:` → MAJOR).

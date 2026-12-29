# Analytics — formulas, assumptions and limits

Module: `src/analytics/`. Owner: Raphaël (@wh1t3r0s3-12).
Input: the long price table of contract 1 (`date`, `ticker`, `close`, `source`).
Output: the snapshot of contract 2, built by `build_snapshot`.

## Pipeline

```
load_prices (src/data)  →  align  →  total_return / daily_returns / base_100
                                  →  relative_performance  →  build_snapshot  →  dashboard
```

The dashboard performs no financial calculation: it only displays the snapshot.

## Notation

For a ticker $i \in \{\text{SP500}, \text{MSFT}, \text{LLY}\}$, $C_{i,t}$ is its adjusted close on
date $t$. $\mathcal{T}$ is the set of dates common to the three series, with first date $t_0$ and
last date $t_N$.

## 1. Alignment — `align.py`

$$\mathcal{T} = \mathcal{D}_{\text{SP500}} \cap \mathcal{D}_{\text{MSFT}} \cap \mathcal{D}_{\text{LLY}}$$

Only the dates where **all three** series have a close are kept, sorted by date. A date missing in
one series is removed from all of them, so every comparison uses the same days.
`dropped_dates` counts, for each ticker, how many of its dates were removed. The snapshot reports
it in `dropped_dates` and in `warnings`.

## 2. Returns — `returns.py`

Daily arithmetic return, in %:

$$r_{i,t} = \left(\frac{C_{i,t}}{C_{i,t-1}} - 1\right) \times 100, \quad t \in \mathcal{T} \setminus \{t_0\}$$

Total return over the window, in %:

$$R_i = \left(\frac{C_{i,t_N}}{C_{i,t_0}} - 1\right) \times 100$$

## 3. Base 100 — `base100.py`

$$B_{i,t} = \frac{C_{i,t}}{C_{i,t_0}} \times 100, \qquad B_{i,t_0} = 100$$

It puts the three series on the same scale (S&P 500 ≈ several thousand points, MSFT and LLY in
dollars). Consistency check: $B_{i,t_N} = 100 + R_i$.

## 4. Relative performance — `compare.py`

$$\Delta_i = R_i - R_{\text{SP500}} \quad \text{(percentage points)}$$

$\Delta_i > 0$: the instrument outperformed the S&P 500. $\Delta_{\text{SP500}} = 0$ by
construction. A difference of two percentages is expressed in **percentage points**, not in %.

## 5. Risk metrics (bonus) — `metrics.py`

| Metric | Formula | Unit |
|---|---|---|
| Annualized volatility | $\sigma_i = \operatorname{std}(r_{i,t}) \times \sqrt{252}$ (sample std, `ddof=1`) | % |
| Maximum drawdown | $\min_t \left(\dfrac{B_{i,t}}{\max_{s \le t} B_{i,s}} - 1\right) \times 100$ | % (≤ 0) |
| Correlation | Pearson correlation of $r_{\text{MSFT},t}$ and $r_{\text{LLY},t}$ | none, in $[-1, 1]$ |

## Assumptions

- **Adjusted close**: prices include dividends and splits, so the returns are comparable over the year.
- **No filling**: non-trading days and missing dates are not interpolated or forward-filled; they
  are removed by the alignment.
- **Arithmetic returns**, not log returns: they match the base-100 curve directly.
- **252 trading days** per year for the annualization.
- **Daily frequency**, one-year window, the same for the three series.

## Limits

- The total return only uses the first and last dates: it says nothing about the path in between
  (see volatility and drawdown for that).
- Removing a date common to all series loses a little information when only one series is missing.
- The index (`^GSPC`) is a price index: it excludes dividends, unlike the adjusted closes of MSFT
  and LLY. The comparison slightly favors the two stocks.
- Volatility assumes independent, identically distributed daily returns, which is only an
  approximation.

## Errors

| Situation | Behaviour |
|---|---|
| Empty table | `ValueError` |
| No common date | `ValueError` |
| A series starts at 0 | `ValueError` (return and base 100 undefined) |
| A series missing from the input | `ValueError` raised by `build_snapshot` |
| Fewer than two daily returns | `ValueError` raised by `annualized_volatility` and `correlation` |

## Tests

`tests/test_analytics.py`, `tests/test_snapshot.py`, `tests/test_metrics.py` — 20 tests, no network,
on small hand-written tables whose results can be checked by hand.

```bash
python -m pytest -q
```
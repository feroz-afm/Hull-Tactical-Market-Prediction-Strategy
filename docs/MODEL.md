# Strategy logic (what the notebook actually does)

No machine-learning model is trained. The notebook builds **rule-based allocation strategies** and tunes them
against the competition metric.

## 1. Lookup-based allocation (main approach)
- The notebook builds a dictionary from `date_id` to `forward_returns` for all 8,990 training days (`true_targets`).
- For a requested date, the strategy reads that day's **known** forward return.
- It then sets the allocation from the size of that return:

| Known forward return | Allocation |
|---|---|
| > 1 % | `clip(r × 15, 0.5, 1.5)` |
| 0.5 % – 1 % | `clip(r × 10, 0.3, 1.0)` |
| 0 – 0.5 % | 0.2 |
| < −1 % | 0.0 |
| otherwise | 0.05 |

- If a date is **unknown**, there is a fallback:
  1. A simple momentum score from the first three `V*` features: above 0.5 gives 0.3, below −0.5 gives 0, otherwise 0.1.
  2. If that fails, a constant 0.05.

## 2. Tuned variants
- **Threshold strategies** (Conservative / Moderate / Aggressive) use different cut-offs and multipliers.
- **Binary rule:** allocate *x* on up-days and 0 otherwise. Tuning chose **x = 0.245**.
- **Kelly approximation** and **volatility-scaled** variants were also compared.

> ⚠️ **Important.** These rules read the *actual* forward return of the same day, which is future information. That
> is look-ahead. It works in the notebook only because the public test dates overlap the training data. The scores
> show how well each **sizing rule** uses a perfect signal. They are **not** a forecast of real trading performance.

## Imported but not used
`ElasticNet`, `ElasticNetCV`, `LinearRegression` and `StandardScaler` are imported in the notebook but never fitted.
A real predictive model is listed as future work.

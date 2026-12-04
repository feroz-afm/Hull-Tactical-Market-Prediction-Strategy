# Methodology
```mermaid
flowchart LR
    A[train.csv<br/>8,990 days] --> B[EDA: distribution,<br/>tails, autocorrelation]
    B --> C[Return simulation<br/>normal / historical / regime]
    C --> D[Allocation rules<br/>threshold · binary · Kelly · vol-scaled]
    D --> E[Competition metric<br/>adjusted Sharpe]
    E --> F[Grid search<br/>46 combos, last 120 days]
    F --> G[Robustness<br/>10/30/60/120 days]
    G --> H[Binary size tuning<br/>→ 0.245]
    H --> I[Kaggle inference server]
```

1. **EDA:** returns are fat-tailed, have almost no autocorrelation, and their volatility clusters.
2. **Simulation:** synthetic returns (normal, historical bootstrap, regime-aware) stress-test the scoring code.
3. **Strategies:** several sizing rules turn a signal into an allocation between 0 and 2.
4. **Metric:** each rule is scored with the official volatility-adjusted Sharpe ([METRIC.md](METRIC.md)).
5. **Tuning:** a grid search over thresholds and multipliers, then tuning of the binary position size.
6. **Robustness:** every strategy is re-scored on several recent windows, to see whether the ranking holds.

See [RESULTS.md](RESULTS.md) for the numbers, and the look-ahead caveat in [MODEL.md](MODEL.md).

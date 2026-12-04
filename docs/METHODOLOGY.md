# Methodology
```mermaid
flowchart LR
    A[train.csv] --> B[EDA: returns, volatility, autocorrelation]
    B --> C[Preprocess + scale]
    C --> D[ElasticNet signal]
    D --> E[Allocation rule 0–2]
    E --> F[Custom Sharpe score]
    F --> G[Grid search + threshold tuning]
    G --> H[Robustness test 10/30/60/120 days]
    H --> I[Inference server + submission]
```

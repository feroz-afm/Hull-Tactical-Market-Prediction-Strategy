# Project Features
- Exploratory analysis: distribution tests (Jarque-Bera, Shapiro-Wilk, Anderson-Darling), tail percentiles, autocorrelation, volatility clustering
- Exact re-implementation of the competition's **volatility-adjusted Sharpe**
- Synthetic return simulation (normal, historical bootstrap, regime-aware) to stress-test strategies
- Six allocation rules: threshold (×3), binary, Kelly approximation, volatility-scaled
- Grid search over 46 parameter combinations on the last 120 days
- Robustness testing over 10 / 30 / 60 / 90 / 120-day windows
- Kaggle inference-server setup and `submission.parquet`

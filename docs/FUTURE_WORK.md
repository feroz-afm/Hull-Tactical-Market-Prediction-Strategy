# Future Improvements
1. **A real predictive model with no look-ahead.** Train ElasticNet, LightGBM or XGBoost on the M/E/I/P/V/S/D features with walk-forward validation, and feed its prediction into the tuned sizing rules.
2. **A Hull Moving Average signal.** Use [`src/hma.py`](../src/hma.py) on a price series rebuilt from returns, as a trend filter.
3. Extend the binary-size search beyond 0.245, because the best value sits at the edge of the tested range.
4. Volatility targeting: scale the allocation by predicted risk.
5. Regime detection: bull, bear or sideways.
6. Feature importance and SHAP analysis.

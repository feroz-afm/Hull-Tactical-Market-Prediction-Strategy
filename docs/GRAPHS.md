# Graphs: what they show and why they matter

### Returns distribution (from the notebook)
![Returns distribution](../assets/graphs/returns_distribution.png)
- **Histogram vs normal curve:** the peak is taller and the tails are fatter (excess kurtosis 2.19). Extreme days happen more often than a normal model predicts.
- **Q-Q plot:** both ends bend away from the line. Returns look **clipped at about ±4 %**, so very large moves were capped in the data.
- **Rolling mean and ±2σ band:** the mean stays near 0, while the band widens and narrows. That is **volatility clustering** (the lag-1 autocorrelation of squared returns is 0.26).
- **Forward vs market excess returns:** the two curves overlap, so they are the same target.

### Autocorrelation
![Autocorrelation](../assets/graphs/autocorrelation.png)
- Lag-1 is −0.045, just outside the noise band. All other lags are inside it.
- **Why it matters:** yesterday's return barely predicts today's, so simple momentum signals are weak.

### Strategy comparison
![Strategy comparison](../assets/graphs/strategy_comparison.png)
- The **Enhanced Variable** rule scores best (7.26) on the last 120 days.
- It takes more exposure when the signal is strong (average position 0.19, maximum 0.61).

### Robustness heatmap
![Robustness](../assets/graphs/robustness_heatmap.png)
- The ranking **changes from window to window**:
  - Moderate wins at 10 and 30 days,
  - Aggressive wins at 60 days,
  - Conservative wins at 120 days.
- **Why it matters:** tuning on one window risks overfitting. Kelly and Moderate rank in the top 3 most often.

### Binary size tuning
![Threshold tuning](../assets/graphs/threshold_tuning.png)
- The score rises steadily from 0.20 to 0.245, and the chosen value is the **edge of the tested range**.
- So the true optimum may be higher. Extending the search is a next step.

### Final validation
![Final validation](../assets/graphs/final_validation.png)
- The chosen rule scores 2.32–9.99 across windows (mean 5.35 ± 2.78).
- That **large spread** is another warning that the score depends on the period.

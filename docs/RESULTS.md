# Results

All numbers come from the printed notebook outputs. They are saved in [`results/notebook_results.json`](../results/notebook_results.json),
and the graphs are drawn with [`scripts/plot_results.py`](../scripts/plot_results.py).

> ⚠️ The strategies use the **known** forward return of each day (look-ahead; see [MODEL.md](MODEL.md)).
> The scores compare **position-sizing rules given a perfect signal**. They are **not** real trading performance.

## Data findings
| Statistic | Value |
|---|---|
| Training days | 8,990 (98 columns) |
| Daily return mean / std | 0.047 % / 1.06 % |
| Skewness / excess kurtosis | −0.18 / 2.19 (fat tails) |
| 1 % / 99 % percentile | −3.17 % / +3.15 % |
| Lag-1 autocorrelation | −0.045 (almost none) |
| Volatility clustering (lag-1 of r²) | 0.26 |
| Normality tests | Jarque-Bera 1,844; Shapiro p ≈ 0 → **not normal** |

## Random-strategy baseline (simulation)
A random strategy averages a Sharpe of **−0.53 ± 1.36**, with only **25 %** of runs positive. Without a real edge, the metric punishes you.

## Strategy comparison (last 120 days)
| Strategy | Score | Avg position | Max position |
|---|---:|---:|---:|
| Original Simple | 3.48 | 0.053 | 0.09 |
| **Enhanced Variable** | **7.26** | 0.190 | 0.61 |
| Conservative | 2.42 | 0.035 | 0.325 |
| Aggressive | 5.05 | 0.087 | 0.813 |

The best grid-search setting scored **8.91**: strong threshold 0.5 %, moderate threshold 0.3 %, multipliers 10 / 12.

## Robustness (top-5 per window)
| Window | Best strategy | Score |
|---|---|---:|
| 10 days | Threshold Moderate | 9.48 |
| 30 days | Threshold Moderate | 8.84 |
| 60 days | Threshold Aggressive | 6.74 |
| 120 days | Threshold Conservative | 8.89 |

## Final binary rule (0.245 on up-days)
| Window | 10 | 30 | 60 | 90 | 120 | Mean |
|---|---:|---:|---:|---:|---:|---:|
| Score | 5.64 | 6.12 | 2.66 | 2.32 | 9.99 | **5.35 ± 2.78** |

Compared with the earlier 0.1 setting, the score on the 60-day window went up from **1.22 to 2.66**.

## Takeaways
1. Returns are hard to predict (no autocorrelation, fat tails), so **position sizing and risk control** drive the score.
2. Small average positions (0.1–0.2) score well, because the metric rewards return per unit of risk.
3. Rankings change between windows, so **multi-window validation is essential**.
4. A real, non-look-ahead predictive model is the main next step.

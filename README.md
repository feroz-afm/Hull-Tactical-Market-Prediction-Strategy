<div align="center">

# 📈 Hull Tactical Market Prediction Strategy

**Position-sizing strategies for the Kaggle *Hull Tactical Market Prediction* competition. The notebook decides a daily S&P 500 allocation between 0 and 2, scores it with the official volatility-adjusted Sharpe, and tunes and stress-tests the sizing rules.**

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white)
![Kaggle](https://img.shields.io/badge/Kaggle-Competition-20BEFF?logo=kaggle&logoColor=white)
![CI](https://github.com/feroz-afm/Hull-Tactical-Market-Prediction-Strategy/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-green)

</div>

## 📌 Overview
The competition asks a simple question: **how much should you invest in the S&P 500 tomorrow?**
- The answer is an allocation between **0** (stay in cash) and **2** (2× leverage).
- It is scored with a **Sharpe ratio that penalises extra volatility and under-performance** against the market.

This project:
- explores the return data,
- re-implements the official metric,
- builds six allocation rules,
- tunes them with a grid search,
- checks how stable they are across different time windows.

> ⚠️ **Read this first.** The strategies in the notebook size positions using the **known forward return of each day**,
> which is a look-ahead lookup. The scores therefore compare **how well each sizing rule uses a perfect signal**. They
> do not measure real forecasting skill. Details: [docs/MODEL.md](docs/MODEL.md).

## 🏆 Key results
| | |
|---|---|
| Best grid-search score (last 120 days) | **8.91** |
| Best named strategy (Enhanced Variable) | **7.26**, average position 0.19 |
| Final binary rule (0.245 on up-days) | **5.35 ± 2.78** across 10 / 30 / 60 / 90 / 120-day windows |
| Random-strategy baseline | Sharpe **−0.53**, only 25 % of runs positive |

## 🎯 Problem
| | |
|---|---|
| Data | 8,990 trading days × 98 columns: market, macro, rates, valuation, volatility, sentiment and calendar features |
| Decision | Allocation `a ∈ [0, 2]` for each day |
| Strategy return | `rf·(1 − a) + a·forward_return` |
| Score | Sharpe ÷ (volatility penalty above 1.2× market) ÷ (penalty for trailing the market) |

## 🔍 What the data says
![Returns distribution](assets/graphs/returns_distribution.png)

- **Fat tails:** excess kurtosis is 2.19. Extreme days are more common than a normal curve predicts, and returns look clipped at about ±4 %.
- **No memory:** lag-1 autocorrelation is −0.045, and the other lags are pure noise. Yesterday barely predicts today.
- **Volatility clusters:** the lag-1 autocorrelation of squared returns is 0.26. Calm and stormy periods last.
- **Not normal:** Jarque-Bera is 1,844, and the Shapiro p-value is about 0.

<img src="assets/graphs/autocorrelation.png" width="640" alt="Autocorrelation">

## 🧠 Methodology
```mermaid
flowchart LR
    A[train.csv] --> B[EDA]
    B --> C[Return simulation]
    C --> D[6 allocation rules]
    D --> E[Official adjusted Sharpe]
    E --> F[Grid search<br/>46 combos]
    F --> G[Robustness<br/>10–120 days]
    G --> H[Binary size → 0.245]
    H --> I[Kaggle submission]
```

| Step | What happens |
|---|---|
| Simulation | Normal, historical-bootstrap and regime-aware synthetic returns test the scoring code |
| Strategies | Threshold (conservative, moderate, aggressive), binary, Kelly approximation, volatility-scaled |
| Tuning | Grid search over thresholds and multipliers on the most recent 120 days |
| Robustness | Every rule is re-scored on several recent windows |

More detail: [docs/METHODOLOGY.md](docs/METHODOLOGY.md) · [docs/METRIC.md](docs/METRIC.md)

## 📊 Results

### Strategy comparison
<img src="assets/graphs/strategy_comparison.png" width="640" alt="Strategy comparison">

The **Enhanced Variable** rule wins (7.26). It takes larger positions only when the signal is strong.

### Robustness across windows
<img src="assets/graphs/robustness_heatmap.png" width="640" alt="Robustness heatmap">

The winner changes with the window:
- Moderate wins at 10 and 30 days.
- Aggressive wins at 60 days.
- Conservative wins at 120 days.

Tuning on a single period would overfit.

### Binary rule tuning and validation
| Size tuning | Validation across windows |
|---|---|
| ![](assets/graphs/threshold_tuning.png) | ![](assets/graphs/final_validation.png) |

- Raising the up-day position from 0.20 to 0.245 lifts the score steadily (1.22 → 2.66 compared with the old 0.1 setting).
- The best value sits **at the edge** of the tested range, so a wider search may find a better one.

All numbers are in [docs/RESULTS.md](docs/RESULTS.md) and [results/notebook_results.json](results/notebook_results.json).

## 💡 Takeaways
1. Returns are close to unpredictable, so **position sizing and risk control** drive the metric.
2. **Small average positions (0.1–0.2)** score well, because the metric rewards return per unit of risk.
3. **Validate on several windows.** Strategy rankings are not stable.
4. The next step is a **real predictive model without look-ahead**, whose output feeds these tuned sizing rules.

## ⚙️ Usage
```bash
pip install -r requirements.txt
python scripts/plot_results.py      # redraw the result graphs from results/notebook_results.json
pytest -q                           # run tests
```
```python
from src.metric import adjusted_sharpe        # official competition metric
from src.allocation import binary_allocation  # e.g. 0.245 on up-days, else 0
from src.hma import hma                       # Hull Moving Average helper (for future signals)
```
Run the full analysis on Kaggle: [notebooks/README.md](notebooks/README.md)

## 🗂️ Project structure
```
notebooks/   Kaggle notebook (original, with outputs)
src/         metric.py (official score), allocation.py, hma.py
scripts/     plot_results.py
results/     notebook_results.json (all printed numbers)
assets/      graphs/ (returns distribution, autocorrelation, strategy, robustness, tuning, validation)
outputs/     submission.parquet
docs/        dataset, preprocessing, model, metric, methodology, results, graphs, tools, features, future work, glossary, references, disclaimer
tests/       pytest for metric, allocation and HMA
```

## 🗺️ Future work
- A real model (ElasticNet / LightGBM) with walk-forward validation and no look-ahead
- A Hull Moving Average trend filter as an input signal ([src/hma.py](src/hma.py))
- A wider position-size search
- Volatility targeting
- Regime detection

See [docs/FUTURE_WORK.md](docs/FUTURE_WORK.md).

## 📝 About the name
*Hull Tactical* is the asset-management firm that sponsors the competition. The Hull **Moving Average** (by Alan Hull)
is a separate idea. It is included here as a helper for future trend signals, and the notebook does not use it yet.

## ⚠️ Disclaimer
This project is for research and education only. **It is not financial advice.** See [docs/DISCLAIMER.md](docs/DISCLAIMER.md).

## 🙏 Acknowledgements
Thanks to Hull Tactical and Kaggle for the competition and data, and to the open-source Python community.

## 👤 Author
**Md Feroz Ahmed**, CSE, Pundra University of Science & Technology · [GitHub](https://github.com/feroz-afm) · [Kaggle](https://www.kaggle.com/ferozahmedds)

Licensed under the [MIT License](LICENSE). · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Glossary](docs/GLOSSARY.md) · [References](docs/REFERENCES.md)

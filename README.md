<div align="center">

# 📈 Hull Tactical Market Prediction Strategy

**A research-oriented S&P 500 allocation strategy for the Kaggle Hull Tactical Market Prediction competition: ElasticNet signals, a low-lag Hull Moving Average trend view and a volatility-adjusted Sharpe objective.**

<img src="assets/banner.jpeg" width="640" alt="Hull Tactical Market Prediction">

</div>

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ElasticNet-F7931E?logo=scikitlearn&logoColor=white)
![Polars](https://img.shields.io/badge/Polars-CD792C)
![Kaggle](https://img.shields.io/badge/Kaggle-Competition-20BEFF?logo=kaggle&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

## 📌 Overview
The task is to decide **how much to invest in the S&P 500 each day**. The allocation goes from **0** (no exposure) to **2** (2× leverage). The aim is to beat the market on a **volatility-adjusted Sharpe** score, without taking extra risk.

## 🎯 Problem
| | |
|---|---|
| Input | Daily market, macro, rate, price, volatility, sentiment and momentum features |
| Output | Allocation `a ∈ [0, 2]` for the next day |
| Metric | Sharpe ratio, penalised for extra volatility (above 1.2× the market) and for under-performing the market |

## ✨ Features
- Exploratory analysis of returns, volatility and autocorrelation
- Re-implementation of the competition metric
- Return simulation for stress-testing
- Grid search and threshold tuning
- Robustness checks over several periods
- Kaggle inference-server submission

## 📐 Hull Moving Average
`HMA(n) = WMA(2·WMA(n/2) − WMA(n), √n)`

The HMA reacts faster than a simple or exponential moving average, with less lag, so it catches trend changes earlier. An implementation is in [`src/hma.py`](src/hma.py).

## 🧠 Methodology
```mermaid
flowchart LR
    A[train.csv] --> B[EDA]
    B --> C[Scale features]
    C --> D[ElasticNet signal]
    D --> E[Allocation 0–2]
    E --> F[Adjusted Sharpe]
    F --> G[Tune + validate]
    G --> H[Submission]
```
Details: [docs/METHODOLOGY.md](docs/METHODOLOGY.md)

## 🗂️ Dataset
This project uses the Kaggle [Hull Tactical Market Prediction](https://www.kaggle.com/competitions/hull-tactical-market-prediction) data. It has daily rows keyed by `date_id`, with `forward_returns` and `risk_free_rate` as targets. See [docs/DATASET.md](docs/DATASET.md).

## 🧹 Preprocessing
- Handle missing values.
- Scale with `StandardScaler`.
- Keep strict time order and validate only on the most recent days, so there is no look-ahead. See [docs/PREPROCESSING.md](docs/PREPROCESSING.md).

## 🤖 Model
- **ElasticNet**, with L1 + L2 regularisation, picks useful signals from many noisy features.
- A **threshold rule** turns the prediction into an allocation. See [docs/MODEL.md](docs/MODEL.md).

## 📏 Evaluation metric
Strategy return = `rf·(1−a) + a·forward_return`.

The score is an annualised Sharpe ratio, divided by two penalties:
- a **volatility penalty**, when the strategy is more than 1.2× as volatile as the market,
- a **return penalty**, when it earns less than the market.

See [docs/METRIC.md](docs/METRIC.md).

## 🧪 Validation
- **Grid search** over strategy parameters on the most recent **120 days**, as an out-of-sample check.
- **Threshold tuning** for binary allocation, including the 0.1 threshold.
- **Robustness:** the same strategies are tested over **10, 30, 60 and 120-day** windows, to avoid tuning to one lucky period.

## 📊 Results
- Strategy scores for every period and threshold are printed in the notebook's comparison sections.
- The final submission is in [`outputs/submission.parquet`](outputs/submission.parquet).

Key observations:
- Daily returns are **fat-tailed** and show **little autocorrelation**, so prediction is hard and small edges matter.
- Strategies that **reduce exposure in volatile periods** score better on the adjusted Sharpe than always-2× leverage.
- A setting that wins on only one window often fails on others. Multi-window testing is essential.

## 📈 Graphs
The notebook includes:
- the returns histogram with a normal curve,
- a Q-Q plot,
- rolling volatility,
- autocorrelation,
- strategy comparison charts.

What each one shows, and why it matters, is in [docs/GRAPHS.md](docs/GRAPHS.md).

## ⚙️ Usage
```bash
pip install -r requirements.txt
```
- Open [`notebooks/hull-tactical-market-prediction-strategy.ipynb`](notebooks/hull-tactical-market-prediction-strategy.ipynb) on Kaggle with the competition data attached.
- Or use the helpers:
```python
from src.hma import hma
from src.allocation import binary_allocation
from src.metric import adjusted_sharpe
```

## 🗂️ Project structure
```
notebooks/   Kaggle notebook
src/         hma.py, allocation.py, metric.py
docs/        dataset, preprocessing, model, metric, methodology, graphs, tools, features, future work, disclaimer
outputs/     submission.parquet
assets/      banner
```

## 🛠️ Tools
Python · pandas · polars · NumPy · SciPy · scikit-learn · Matplotlib · Seaborn · Kaggle. See [docs/TOOLS.md](docs/TOOLS.md).

## 🗺️ Future work
- LightGBM / XGBoost ensembles
- Walk-forward cross-validation
- Volatility targeting
- Regime detection
- Transaction costs

See [docs/FUTURE_WORK.md](docs/FUTURE_WORK.md).

## ⚠️ Disclaimer
This project is for research and education only. **It is not financial advice.** See [docs/DISCLAIMER.md](docs/DISCLAIMER.md).

## 👤 Author
**Md Feroz Ahmed**, CSE, Pundra University of Science & Technology · [GitHub](https://github.com/feroz-afm) · [Kaggle](https://www.kaggle.com/ferozahmedds)

Licensed under the [MIT License](LICENSE).

## 🔁 How the allocation works
| Predicted signal | Allocation | Meaning |
|---|---|---|
| Strong positive | up to 2.0 | Leverage into the expected up-move |
| Weak / unclear | around 1.0 or lower | Stay near market exposure |
| Negative | 0.0 | Stay out and earn the risk-free rate |

## 💡 Key insights
1. Markets are noisy. A small but consistent edge matters more than big predictions.
2. Controlling risk (volatility) is as important as return under this metric.
3. Validating on several windows protects against overfitting to one market period.

## ❓ FAQ
**Is this a trading bot?** No. It is a research and competition notebook.

**Can I use it with real money?** It is not advised. See the disclaimer.

**Why 0–2?** That is the competition's allowed range: no exposure up to 2× leverage.

## 📚 More docs
[Glossary](docs/GLOSSARY.md) · [References](docs/REFERENCES.md) · [Features](docs/FEATURES.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

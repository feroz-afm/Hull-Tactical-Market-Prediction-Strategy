# Dataset
- **Source:** Kaggle competition [Hull Tactical Market Prediction](https://www.kaggle.com/competitions/hull-tactical-market-prediction)
- **Files:** `train.csv` (daily history with features, `forward_returns`, `risk_free_rate`, `market_forward_excess_returns`) and `test.csv`
- **Key column:** `date_id`, a daily index
- **Task:** predict a daily allocation to the S&P 500 between **0 and 2** (0 = no exposure, 1 = fully invested, 2 = 2× leverage)
- **Feature groups:** market (M\*), macro (E\*), interest rates (I\*), price/valuation (P\*), volatility (V\*), sentiment (S\*) and momentum/dummy (D\*)

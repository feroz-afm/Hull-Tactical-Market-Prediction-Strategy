# Dataset
- **Source:** Kaggle competition [Hull Tactical Market Prediction](https://www.kaggle.com/competitions/hull-tactical-market-prediction). It is sponsored by Hull Tactical, an asset-management firm.
- **Files:** `train.csv` with 8,990 daily rows × 98 columns, and `test.csv` with 10 rows.
- **Key columns:** `date_id`, `forward_returns`, `risk_free_rate`, `market_forward_excess_returns`.
- **Feature groups:** market (M\*), macro (E\*), interest rates (I\*), price/valuation (P\*), volatility (V\*), sentiment (S\*), dummy/calendar (D\*).
- **Task:** choose a daily allocation to the S&P 500 between **0 and 2** (0 = no exposure, 1 = fully invested, 2 = 2× leverage).

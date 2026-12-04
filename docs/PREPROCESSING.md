# Data preparation
1. Load `train.csv` (8,990 rows × 98 columns) and `test.csv` (10 rows).
2. Check the target: `forward_returns` has no missing values. It is almost identical to `market_forward_excess_returns`, with a correlation of 1.00.
3. Build the `date_id → forward_returns` lookup dictionary.
4. For validation, keep the **most recent** 10 / 30 / 60 / 90 / 120 days in time order. There is no random split.

No feature scaling or imputation is used, because no model is trained.
`src/` contains helpers for the future-model work.

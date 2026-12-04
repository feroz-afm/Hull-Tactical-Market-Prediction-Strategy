# Preprocessing & Scaling
1. Load `train.csv` and `test.csv`, and sort by `date_id`.
2. Handle missing values. Early dates have many empty features, so forward-fill or fill with the median.
3. Scale the features with `StandardScaler` so that ElasticNet coefficients can be compared.
4. Keep strict **time order**. Validation always uses the most recent days (10, 30, 60 or 120), never a random split, to avoid look-ahead bias.

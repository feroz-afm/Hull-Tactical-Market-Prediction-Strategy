# Model
- **ElasticNet / ElasticNetCV** (scikit-learn): linear regression with combined L1 + L2 regularisation.
  - L1 keeps only useful features from the many noisy ones.
  - L2 keeps the coefficients stable when features are correlated.
- **LinearRegression:** a simple baseline.
- **Hull Moving Average (HMA) idea:** a low-lag trend filter used for trend and momentum context.
- **Allocation rule:** the predicted return is turned into an allocation in **[0, 2]** with a threshold:
  - a strong positive signal gives high exposure,
  - a weak or negative signal gives low or zero exposure.

# Evaluation metric: volatility-adjusted Sharpe
This is the competition's official score. The notebook re-implements it exactly, and so does [`src/metric.py`](../src/metric.py).

1. **Strategy return:** `r_s = rf·(1 − a) + a·r_m`, where `a ∈ [0, 2]`.
2. **Sharpe:** the geometric mean excess return divided by the standard deviation of `r_s`, then multiplied by √252.
3. **Volatility penalty:** `1 + max(0, vol_s / vol_m − 1.2)`. Risk up to 1.2× the market is free.
4. **Return penalty:** `1 + gap² / 100`, where `gap` is how far the strategy trails the market in annual %.
5. **Score:** `Sharpe / (volatility penalty × return penalty)`.

So the goal is to beat the market **without taking much more risk**.

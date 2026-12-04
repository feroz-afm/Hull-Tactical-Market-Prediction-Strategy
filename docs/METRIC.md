# Evaluation metric: volatility-adjusted Sharpe
1. **Strategy return** each day is `rf × (1 − a) + a × forward_return`, where `a` is the allocation, between 0 and 2.
2. **Sharpe ratio** is the mean excess return divided by its standard deviation, annualised with √252.
3. **Volatility penalty:**
   - If the strategy is more than 1.2× as volatile as the market, the score is reduced.
4. **Return penalty:**
   - If the strategy earns less than the market, the score is reduced.

So the goal is not only to beat the market. The strategy must do it **without taking much more risk**.

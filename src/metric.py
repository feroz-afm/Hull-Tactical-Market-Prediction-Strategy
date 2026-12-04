"""Volatility-adjusted Sharpe ratio, the Hull Tactical competition metric (same logic as the notebook's score())."""
import numpy as np

MIN_INVESTMENT, MAX_INVESTMENT = 0.0, 2.0
TRADING_DAYS = 252


def adjusted_sharpe(allocation, forward_returns, risk_free):
    """Score a series of daily allocations in [0, 2]. Higher is better."""
    a = np.asarray(allocation, dtype=float)
    if a.max() > MAX_INVESTMENT or a.min() < MIN_INVESTMENT:
        raise ValueError("allocation must be within [0, 2]")
    fr = np.asarray(forward_returns, dtype=float)
    rf = np.asarray(risk_free, dtype=float)
    n = len(a)

    strat = rf * (1 - a) + a * fr
    strat_mean_excess = np.prod(1 + (strat - rf)) ** (1 / n) - 1      # geometric mean excess return
    strat_std = strat.std(ddof=1)
    if strat_std == 0:
        raise ZeroDivisionError("strategy returns have zero variance")
    sharpe = strat_mean_excess / strat_std * np.sqrt(TRADING_DAYS)
    strat_vol = strat_std * np.sqrt(TRADING_DAYS) * 100

    mkt_mean_excess = np.prod(1 + (fr - rf)) ** (1 / n) - 1
    mkt_vol = fr.std(ddof=1) * np.sqrt(TRADING_DAYS) * 100

    vol_penalty = 1 + (max(0.0, strat_vol / mkt_vol - 1.2) if mkt_vol > 0 else 0.0)
    return_gap = max(0.0, (mkt_mean_excess - strat_mean_excess) * 100 * TRADING_DAYS)
    return_penalty = 1 + return_gap ** 2 / 100
    return float(min(sharpe / (vol_penalty * return_penalty), 1_000_000))

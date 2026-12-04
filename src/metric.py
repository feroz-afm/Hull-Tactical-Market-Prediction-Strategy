"""Simplified volatility-adjusted Sharpe score (see docs/METRIC.md)."""
import numpy as np


def adjusted_sharpe(allocation, forward_returns, risk_free):
    a = np.clip(np.asarray(allocation, float), 0, 2)
    fr, rf = np.asarray(forward_returns, float), np.asarray(risk_free, float)
    strat = rf * (1 - a) + a * fr
    excess = strat - rf
    sd = strat.std()
    if sd == 0:
        return 0.0
    sharpe = excess.mean() / sd * np.sqrt(252)
    vol_ratio = sd / fr.std() if fr.std() else 1.0
    vol_penalty = 1 + max(0.0, vol_ratio - 1.2)
    gap = max(0.0, (fr - rf).mean() - excess.mean()) * 252 * 100
    return_penalty = 1 + gap ** 2 / 100
    return float(sharpe / (vol_penalty * return_penalty))

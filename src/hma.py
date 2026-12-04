"""Hull Moving Average: a low-lag trend indicator."""
import numpy as np
import pandas as pd


def wma(series: pd.Series, n: int) -> pd.Series:
    """Weighted moving average with linear weights 1..n."""
    weights = np.arange(1, n + 1)
    return series.rolling(n).apply(lambda x: np.dot(x, weights) / weights.sum(), raw=True)


def hma(series: pd.Series, n: int) -> pd.Series:
    """HMA(n) = WMA(2 * WMA(n/2) - WMA(n), sqrt(n))."""
    half, root = max(1, n // 2), max(1, int(np.sqrt(n)))
    return wma(2 * wma(series, half) - wma(series, n), root)

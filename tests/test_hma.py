import pandas as pd

from src.hma import hma, wma


def test_wma_constant_series():
    s = pd.Series([5.0] * 20)
    assert wma(s, 4).dropna().eq(5.0).all()


def test_hma_follows_trend():
    s = pd.Series(range(50), dtype=float)
    assert hma(s, 9).dropna().is_monotonic_increasing

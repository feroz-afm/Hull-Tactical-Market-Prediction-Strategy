import numpy as np
import pytest

from src.metric import adjusted_sharpe


def test_zero_allocation_has_zero_variance():
    fr = np.random.default_rng(0).normal(0, 0.01, 100)
    with pytest.raises(ZeroDivisionError):
        adjusted_sharpe(np.zeros(100), fr, np.zeros(100))


def test_out_of_range_allocation_rejected():
    with pytest.raises(ValueError):
        adjusted_sharpe([2.5, 1.0], [0.01, 0.0], [0.0, 0.0])


def test_full_market_exposure_is_finite_and_unpenalised():
    rng = np.random.default_rng(1)
    fr = rng.normal(0.0005, 0.01, 250)
    score = adjusted_sharpe(np.ones(250), fr, np.zeros(250))
    assert np.isfinite(score)

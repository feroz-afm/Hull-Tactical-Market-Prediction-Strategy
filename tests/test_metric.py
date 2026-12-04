import numpy as np

from src.metric import adjusted_sharpe


def test_zero_allocation_gives_zero():
    fr = np.random.default_rng(0).normal(0, 0.01, 100)
    assert adjusted_sharpe(np.zeros(100), fr, np.zeros(100)) == 0.0


def test_score_is_finite():
    rng = np.random.default_rng(1)
    fr = rng.normal(0.0005, 0.01, 250)
    assert np.isfinite(adjusted_sharpe(np.ones(250), fr, np.zeros(250)))

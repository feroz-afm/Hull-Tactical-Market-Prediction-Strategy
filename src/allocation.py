"""Turn a predicted return into a daily allocation in [0, 2]."""
import numpy as np

MIN_INVESTMENT, MAX_INVESTMENT = 0.0, 2.0


def binary_allocation(pred, threshold=0.0, high=2.0, low=0.0):
    """Full exposure (high) when the prediction is above the threshold, otherwise low."""
    return np.where(np.asarray(pred) > threshold, high, low)


def scaled_allocation(pred, scale=1.0, base=1.0):
    """A continuous allocation around a base exposure, clipped to [0, 2]."""
    return np.clip(base + scale * np.asarray(pred), MIN_INVESTMENT, MAX_INVESTMENT)

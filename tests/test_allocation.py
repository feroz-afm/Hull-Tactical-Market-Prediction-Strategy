from src.allocation import binary_allocation, scaled_allocation


def test_binary_allocation():
    assert list(binary_allocation([0.01, -0.02], threshold=0)) == [2.0, 0.0]


def test_scaled_allocation_is_clipped():
    out = scaled_allocation([10, -10, 0])
    assert out.max() <= 2 and out.min() >= 0 and out[2] == 1

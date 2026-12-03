import pytest

from fdir_rule_engine.telemetry import is_out_of_bounds


def test_is_out_of_bounds_false_when_inside_range():
    assert is_out_of_bounds(value=25.0, low=0.0, high=50.0) is False


def test_is_out_of_bounds_false_at_boundaries():
    assert is_out_of_bounds(value=0.0, low=0.0, high=50.0) is False
    assert is_out_of_bounds(value=50.0, low=0.0, high=50.0) is False


@pytest.mark.parametrize(
    ("value", "low", "high"),
    [
        pytest.param(-1.0, 0.0, 50.0, id="below-low"),
        pytest.param(51.0, 0.0, 50.0, id="above-high"),
    ],
)
def test_is_out_of_bounds_true_when_outside_range(value, low, high):
    assert is_out_of_bounds(value=value, low=low, high=high) is True


def test_is_out_of_bounds_rejects_inverted_bounds():
    with pytest.raises(ValueError):
        is_out_of_bounds(value=10.0, low=50.0, high=20.0)

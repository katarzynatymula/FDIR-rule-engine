import pytest

from fdir_rule_engine.recovery import map_fault_action


def test_nominal_when_fault_inactive():
    assert map_fault_action(fault_active=False, action="SAFE_MODE") == "NOMINAL"


def test_returns_action_when_fault_active():
    assert map_fault_action(fault_active=True, action="SAFE_MODE") == "SAFE_MODE"


@pytest.mark.parametrize("bad_action", ["", "   "])
def test_rejects_empty_or_blank_action(bad_action):
    with pytest.raises(ValueError):
        map_fault_action(fault_active=True, action=bad_action)

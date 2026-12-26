import json

import pytest

from fdir_rule_engine.main import main
from fdir_rule_engine.rule_engine import (
    compare,
    config_error,
    evaluate_rule,
    evaluate_rules,
    load_rules,
)

RULE = {
    "id": "BAT_TEMP_HIGH",
    "parameter": "battery_temperature_c",
    "operator": ">",
    "threshold": 40,
    "severity": "critical",
}


def test_load_rules(tmp_path):
    path = tmp_path / "rules.json"
    path.write_text(json.dumps([RULE]), encoding="utf-8")
    assert load_rules(path) == [RULE]


def test_empty_and_wrong_shape():
    assert config_error([])
    assert config_error({})
    assert config_error([5])


def test_missing_fields():
    for key in RULE:
        rule = RULE.copy()
        del rule[key]
        assert config_error([rule])


def test_invalid_condition():
    assert config_error([dict(RULE, operator="!=")])
    assert config_error([dict(RULE, threshold="40")])
    assert config_error([dict(RULE, threshold=True)])


def test_invalid_options():
    assert config_error([dict(RULE, severity="bad")])
    assert config_error([dict(RULE, enabled="yes")])
    assert config_error([dict(RULE, subsystem=1)])


def test_duplicate_ids():
    assert config_error([RULE, RULE.copy()])


def test_invalid_config_file(tmp_path):
    path = tmp_path / "rules.json"
    path.write_text("[]", encoding="utf-8")
    assert load_rules(path) is None


def test_bad_json(tmp_path):
    path = tmp_path / "rules.json"
    path.write_text("[", encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        load_rules(path)


def test_greater():
    assert compare(41, ">", 40) is True
    assert compare(39, ">", 40) is False
    assert compare(40, ">", 40) is False


def test_less():
    assert compare(39, "<", 40) is True
    assert compare(41, "<", 40) is False
    assert compare(40, "<", 40) is False


def test_greater_equal():
    assert compare(41, ">=", 40) is True
    assert compare(39, ">=", 40) is False
    assert compare(40, ">=", 40) is True


def test_less_equal():
    assert compare(39, "<=", 40) is True
    assert compare(41, "<=", 40) is False
    assert compare(40, "<=", 40) is True


def test_equal():
    assert compare(40, "==", 40) is True
    assert compare(41, "==", 40) is False
    assert compare(39, "==", 40) is False


def test_unknown_operator():
    assert compare(40, "!", 40) is None


def test_rule_result():
    result = evaluate_rule({"battery_temperature_c": 45}, RULE)
    assert result["rule"] == RULE
    assert result["value"] == 45
    assert result["triggered"] is True


def test_normal_rule():
    assert evaluate_rule({"battery_temperature_c": 20}, RULE)["triggered"] is False


def test_unknown_measurement():
    assert evaluate_rule({}, RULE)["triggered"] is None
    assert evaluate_rule({"battery_temperature_c": "bad"}, RULE)["triggered"] is None


def test_multiple_rules():
    second = dict(RULE, id="SECOND", threshold=50)
    results = evaluate_rules({"battery_temperature_c": 45}, [RULE, second])
    assert results[0]["triggered"] is True
    assert results[1]["triggered"] is False
    assert results[1]["rule"]["id"] == "SECOND"


def test_disabled_rule():
    disabled = dict(RULE, enabled=False)
    assert evaluate_rules({"battery_temperature_c": 45}, [disabled]) == []


def test_invalid_rules():
    assert evaluate_rules({}, [dict(RULE, operator="!")]) is None


def test_example_config():
    rules = load_rules("config/rules.json")
    assert len(rules) == 2


def test_rules_command():
    assert main(["rules", "data/normal_telemetry.csv", "config/rules.json"]) == 0


def test_rules_missing_arguments():
    assert main(["rules"]) == 1


def test_rules_bad_config(tmp_path):
    path = tmp_path / "rules.json"
    path.write_text("[]", encoding="utf-8")
    assert main(["rules", "data/normal_telemetry.csv", str(path)]) == 1


def test_rules_malformed_json(tmp_path):
    path = tmp_path / "rules.json"
    path.write_text("[", encoding="utf-8")
    assert main(["rules", "data/normal_telemetry.csv", str(path)]) == 1

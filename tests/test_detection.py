import pandas as pd

from fdir_rule_engine.fault_detector import (
    detect_faults,
    evaluate_samples,
    make_event,
    next_state,
)
from fdir_rule_engine.main import main
from fdir_rule_engine.rule_engine import load_rules
from fdir_rule_engine.telemetry import load_telemetry

RULE = {
    "id": "BAT_TEMP_HIGH",
    "parameter": "battery_temperature_c",
    "operator": ">",
    "threshold": 40,
    "severity": "critical",
}


def test_make_event():
    event = make_event(1, "2026-12-25 10:00", RULE)
    assert event["id"] == 1
    assert event["rule_id"] == RULE["id"]
    assert event["state"] == "active"


def test_event_details():
    event = make_event(2, "2026-12-25 10:01", RULE, "cleared")
    assert event["timestamp"] == "2026-12-25 10:01"
    assert event["severity"] == "critical"
    assert event["state"] == "cleared"


def make_data(temperatures):
    times = pd.date_range("2026-12-25", periods=len(temperatures), freq="min")
    data = {"timestamp": times}
    data["battery_temperature_c"] = temperatures
    data["battery_voltage_v"] = [28] * len(temperatures)
    return pd.DataFrame(data)


def test_evaluate_samples():
    rows = evaluate_samples(make_data([20, 45]), [RULE])
    assert rows[0]["results"][0]["triggered"] is False
    assert rows[1]["results"][0]["triggered"] is True


def test_invalid_configuration():
    assert evaluate_samples(make_data([20]), []) is None


def test_optional_measurement_missing():
    rule = dict(RULE, parameter="battery_current_a")
    rows = evaluate_samples(make_data([20]), [rule])
    assert rows[0]["results"][0]["triggered"] is None


def test_detect_fault():
    events = detect_faults(make_data([20, 45]), [RULE])
    assert len(events) == 1
    assert events[0]["value"] == 45
    assert events[0]["rule_id"] == RULE["id"]


def test_no_fault():
    assert detect_faults(make_data([20, 21]), [RULE]) == []


def test_bad_detection_config():
    assert detect_faults(make_data([20]), []) is None


def test_fault_state():
    assert next_state("cleared", True) == "active"
    assert next_state("active", False) == "cleared"
    assert next_state("active", None) == "active"


def test_warning_severity():
    rule = dict(RULE, severity="warning")
    events = detect_faults(make_data([45]), [rule])
    assert events[0]["severity"] == "warning"


def test_invalid_severity():
    rule = dict(RULE, severity="unknown")
    assert detect_faults(make_data([45]), [rule]) is None


def test_repeated_fault():
    events = detect_faults(make_data([45, 46, 47]), [RULE])
    assert len(events) == 1


def test_fault_clears_and_returns():
    events = detect_faults(make_data([45, 46, 20, 45]), [RULE])
    assert [event["state"] for event in events] == ["active", "cleared", "active"]
    assert [event["id"] for event in events] == [1, 2, 3]


def test_unknown_does_not_clear():
    data = make_data([20, 20, 20])
    data["battery_current_a"] = [50, None, 20]
    rule = dict(RULE, parameter="battery_current_a")
    events = detect_faults(data, [rule])
    assert [event["state"] for event in events] == ["active", "cleared"]


def test_demo_events():
    rules = load_rules("config/rules.json")
    events = detect_faults(load_telemetry("data/fault_demo.csv"), rules)
    assert len(events) == 6
    assert events[0]["rule_id"] == "BAT_TEMP_HIGH"
    assert events[-1]["state"] == "cleared"


def test_normal_csv():
    rules = load_rules("config/rules.json")
    assert detect_faults(load_telemetry("data/normal_telemetry.csv"), rules) == []


def test_detection_command():
    assert main(["detect", "data/fault_demo.csv", "config/rules.json"]) == 0


def test_normal_command():
    assert main(["detect", "data/normal_telemetry.csv", "config/rules.json"]) == 0


def test_detection_missing_arguments():
    assert main(["detect"]) == 1


def test_detection_bad_config(tmp_path):
    path = tmp_path / "rules.json"
    path.write_text("[]", encoding="utf-8")
    assert main(["detect", "data/fault_demo.csv", str(path)]) == 1

from fdir_rule_engine.fault_detector import make_event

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

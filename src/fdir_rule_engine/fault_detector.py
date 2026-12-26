from fdir_rule_engine.rule_engine import checked_rules, evaluate_rules
from fdir_rule_engine.telemetry import validate_telemetry


def make_event(number, timestamp, rule, state="active"):
    event = {"id": number, "timestamp": str(timestamp), "rule_id": rule["id"]}
    event["severity"] = rule["severity"]
    event["state"] = state
    return event


def get_samples(data):
    data = validate_telemetry(data)
    if data["timestamp"].isna().any():
        print("Error: Missing timestamp")
        return None
    return data.sort_values("timestamp", kind="stable").to_dict("records")


def evaluate_sample(sample, rules):
    return {"timestamp": sample["timestamp"], "results": evaluate_rules(sample, rules)}


def evaluate_rows(samples, rules):
    rows = []
    for sample in samples:
        rows.append(evaluate_sample(sample, rules))
    return rows


def evaluate_samples(data, rules):
    if checked_rules(rules) is None:
        return None
    samples = get_samples(data)
    return None if samples is None else evaluate_rows(samples, rules)


def append_event(events, timestamp, result, state="active"):
    event = make_event(len(events) + 1, timestamp, result["rule"], state)
    event["value"] = result["value"]
    events.append(event)


def record_triggers(events, row):
    for result in row["results"]:
        if result["triggered"] is True:
            append_event(events, row["timestamp"], result)


def collect_events(rows):
    events = []
    for row in rows:
        record_triggers(events, row)
    return events


def detect_faults(data, rules):
    rows = evaluate_samples(data, rules)
    if rows is None:
        return None
    return collect_events(rows)

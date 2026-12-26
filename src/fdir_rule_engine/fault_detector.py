from fdir_rule_engine.rule_engine import checked_rules, evaluate_rules, load_rules
from fdir_rule_engine.telemetry import load_telemetry, validate_telemetry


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


def next_state(previous, triggered):
    if triggered is None:
        return previous
    return "active" if triggered else "cleared"


def update_state(states, result):
    rule_id = result["rule"]["id"]
    previous = states.get(rule_id, "cleared")
    states[rule_id] = next_state(previous, result["triggered"])
    return states[rule_id]


def record_transition(events, states, timestamp, result):
    old = states.get(result["rule"]["id"], "cleared")
    new = update_state(states, result)
    if old != new:
        append_event(events, timestamp, result, new)


def record_triggers(events, states, row):
    for result in row["results"]:
        if result["triggered"] is None:
            print(f"Skipped {result['rule']['id']} at {row['timestamp']}")
        record_transition(events, states, row["timestamp"], result)


def collect_events(rows):
    events = []
    states = {}
    for row in rows:
        record_triggers(events, states, row)
    return events


def detect_faults(data, rules):
    rows = evaluate_samples(data, rules)
    if rows is None:
        return None
    return collect_events(rows)


def print_events(events):
    if not events:
        print("No fault events")
    for event in events:
        print(event["timestamp"], event["rule_id"], event["state"], event["severity"])


def report_detection(data, rules):
    events = detect_faults(data, rules)
    if events is None:
        return 1
    print_events(events)
    return 0


def run_detection_command(args):
    if len(args) != 2:
        print("Usage: fdir-skeleton detect <telemetry.csv> <rules.json>")
        return 1
    return report_detection(load_telemetry(args[0]), load_rules(args[1]))

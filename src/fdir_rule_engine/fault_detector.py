def make_event(number, timestamp, rule, state="active"):
    event = {"id": number, "timestamp": str(timestamp), "rule_id": rule["id"]}
    event["severity"] = rule["severity"]
    event["state"] = state
    return event

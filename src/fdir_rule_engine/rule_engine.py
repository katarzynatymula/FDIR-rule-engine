import json
import math
from pathlib import Path

import pandas as pd

from fdir_rule_engine.telemetry import PARAMETERS, load_telemetry, validate_telemetry

OPERATORS = [">", "<", ">=", "<=", "=="]
SEVERITIES = ["warning", "critical"]


def valid_number(value):
    if isinstance(value, bool):
        return False
    return isinstance(value, (int, float)) and math.isfinite(value)


def identity_error(rule):
    if not isinstance(rule.get("id"), str) or not rule["id"].strip():
        return "Missing or invalid id"
    if rule.get("parameter") not in list(PARAMETERS):
        return "Unknown parameter"


def condition_error(rule):
    if rule.get("operator") not in OPERATORS:
        return "Invalid operator"
    if not valid_number(rule.get("threshold")):
        return "Invalid threshold"


def option_error(rule):
    if rule.get("severity") not in SEVERITIES:
        return "Invalid severity"
    if not isinstance(rule.get("enabled", True), bool):
        return "Invalid enabled flag"


def subsystem_error(rule):
    if not isinstance(rule.get("subsystem", ""), str):
        return "Invalid subsystem"


def rule_error(rule):
    if not isinstance(rule, dict):
        return "Rule must be an object"
    error = identity_error(rule) or condition_error(rule)
    return error or option_error(rule) or subsystem_error(rule)


def first_rule_error(rules):
    for rule in rules:
        error = rule_error(rule)
        if error:
            return error


def duplicate_error(rules):
    ids = []
    for rule in rules:
        ids.append(rule["id"])
    if len(ids) != len(set(ids)):
        return "Duplicate rule id"


def config_error(rules):
    if not isinstance(rules, list) or not rules:
        return "Expected a non-empty list of rules"
    return first_rule_error(rules) or duplicate_error(rules)


def checked_rules(rules):
    error = config_error(rules)
    if error:
        print(f"Error: {error}")
        return None
    return rules


def load_rules(path):
    rules = json.loads(Path(path).read_text(encoding="utf-8"))
    return checked_rules(rules)


def compare(value, operator, threshold):
    results = {">": value > threshold, "<": value < threshold}
    results.update({">=": value >= threshold, "<=": value <= threshold})
    results["=="] = value == threshold
    return results.get(operator)


def numeric_value(value):
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        return None
    number = pd.to_numeric(value, errors="coerce")
    return number if math.isfinite(number) else None


def evaluate_rule(sample, rule):
    value = numeric_value(sample.get(rule["parameter"]))
    triggered = None
    if value is not None:
        triggered = compare(value, rule["operator"], rule["threshold"])
    return {"rule": rule, "value": value, "triggered": triggered}


def evaluate_enabled(sample, rules):
    results = []
    for rule in rules:
        if rule.get("enabled", True):
            results.append(evaluate_rule(sample, rule))
    return results


def evaluate_rules(sample, rules):
    if checked_rules(rules) is None:
        return None
    return evaluate_enabled(sample, rules)


def print_rule_results(results):
    for result in results:
        print(result["rule"]["id"], result["triggered"])


def report_rules(data, rules):
    if rules is None:
        return 1
    sample = validate_telemetry(data).iloc[0].to_dict()
    print_rule_results(evaluate_rules(sample, rules))
    return 0


def run_rules_command(args):
    if len(args) != 2:
        print("Usage: fdir-skeleton rules <telemetry.csv> <rules.json>")
        return 1
    return report_rules(load_telemetry(args[0]), load_rules(args[1]))

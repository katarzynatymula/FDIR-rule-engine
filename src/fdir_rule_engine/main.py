import sys

from fdir_rule_engine.fault_detector import run_detection_command
from fdir_rule_engine.rule_engine import run_rules_command
from fdir_rule_engine.telemetry import PARAMETERS, load_telemetry, validate_telemetry
from fdir_rule_engine.visualization.dashboard import (
    make_preview,
    plot_battery_temperature,
    plot_parameter,
)


def main(args: list[str] | None = None) -> int:
    """Load a telemetry CSV, print a preview and save a plot.

    Optional: --parameter NAME plots that parameter instead of battery temperature.
    """
    if args is None:
        args = sys.argv[1:]

    parameter = None
    if "--parameter" in args:
        index = args.index("--parameter")
        if index + 1 >= len(args):
            print("Error: --parameter needs a name")
            return 1
        parameter = args[index + 1]
        if parameter not in PARAMETERS:
            print(
                f"Error: unknown parameter {parameter}. "
                f"Choose one of: {list(PARAMETERS)}"
            )
            return 1
        args = args[:index] + args[index + 2 :]

    if len(args) == 0:
        print("Usage: fdir-skeleton <telemetry.csv> [plot.png] [--parameter NAME]")
        print("       fdir-skeleton rules <telemetry.csv> <rules.json>")
        print("       fdir-skeleton detect <telemetry.csv> <rules.json>")
        return 1

    csv_path = args[0]
    plot_path = args[1] if len(args) > 1 else "battery_temperature.png"

    try:
        if args[0] == "rules":
            return run_rules_command(args[1:])
        if args[0] == "detect":
            return run_detection_command(args[1:])
        data = load_telemetry(csv_path)
        data = validate_telemetry(data)
    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}")
        return 1

    print(f"Loaded {len(data)} rows from {csv_path}")
    print(make_preview(data))
    try:
        if parameter is None:
            plot_battery_temperature(data, plot_path)
        else:
            plot_parameter(data, parameter, plot_path)
    except ValueError as error:
        print(f"Error: {error}")
        return 1
    print(f"Plot saved to {plot_path}")
    return 0

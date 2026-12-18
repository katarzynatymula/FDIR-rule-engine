import sys

from fdir_rule_engine.telemetry import load_telemetry, validate_telemetry
from fdir_rule_engine.visualization.dashboard import (
    make_preview,
    plot_battery_temperature,
)


def main(args: list[str] | None = None) -> int:
    """Load a telemetry CSV, print a preview and save a temperature plot."""
    if args is None:
        args = sys.argv[1:]

    if len(args) == 0:
        print("Usage: fdir-skeleton <telemetry.csv> [plot.png]")
        return 1

    csv_path = args[0]
    plot_path = args[1] if len(args) > 1 else "battery_temperature.png"

    try:
        data = load_telemetry(csv_path)
        data = validate_telemetry(data)
    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}")
        return 1

    print(f"Loaded {len(data)} rows from {csv_path}")
    print(make_preview(data))
    plot_battery_temperature(data, plot_path)
    print(f"Plot saved to {plot_path}")
    return 0

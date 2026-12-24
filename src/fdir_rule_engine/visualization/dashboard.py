import pandas as pd
from matplotlib.figure import Figure

from fdir_rule_engine.telemetry import PARAMETERS, get_series


def make_preview(data: pd.DataFrame, rows: int = 5) -> str:
    return data.head(rows).to_string(index=False)


def plot_battery_temperature(data: pd.DataFrame, output_path: str) -> None:
    figure = Figure(figsize=(8, 4))
    axes = figure.subplots()

    axes.plot(data["timestamp"], data["battery_temperature_c"], marker="o")

    axes.set_title("Battery temperature (simulated data)")
    axes.set_xlabel("Time (UTC)")
    axes.set_ylabel("Battery temperature (°C)")

    figure.autofmt_xdate()
    figure.savefig(output_path)


def plot_parameter(data: pd.DataFrame, name: str, output_path: str) -> None:
    """Plot one telemetry parameter against time. Bad samples are skipped."""
    series = get_series(data, name)
    values = pd.to_numeric(series[name], errors="coerce")
    clean = pd.DataFrame({"timestamp": series["timestamp"], name: values}).dropna()
    if clean.empty:
        raise ValueError(f"No valid numeric samples for {name}")

    label = PARAMETERS[name]
    figure = Figure(figsize=(8, 4))
    axes = figure.subplots()

    axes.plot(clean["timestamp"], clean[name], marker="o", label=label)

    axes.set_title(f"{label} over time (simulated data)")
    axes.set_xlabel("Time (UTC)")
    axes.set_ylabel(label)
    axes.legend()

    figure.autofmt_xdate()
    figure.savefig(output_path)

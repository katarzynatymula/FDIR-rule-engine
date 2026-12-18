import pandas as pd
from matplotlib.figure import Figure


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

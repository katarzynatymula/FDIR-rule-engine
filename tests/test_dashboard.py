import pandas as pd

from fdir_rule_engine.visualization.dashboard import (
    make_preview,
    plot_battery_temperature,
)


def make_data():
    return pd.DataFrame(
        {
            "timestamp": pd.to_datetime(["2026-12-08T10:00", "2026-12-08T10:01"]),
            "battery_temperature_c": [20.0, 21.5],
            "battery_voltage_v": [28.0, 27.9],
        }
    )


def test_preview_shows_columns_and_values():
    text = make_preview(make_data())
    assert "battery_temperature_c" in text
    assert "21.5" in text


def test_plot_creates_png_file(tmp_path):
    output_file = tmp_path / "plot.png"
    plot_battery_temperature(make_data(), output_file)
    assert output_file.exists()

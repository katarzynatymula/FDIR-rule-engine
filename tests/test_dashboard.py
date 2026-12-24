import pandas as pd

from fdir_rule_engine.visualization.dashboard import (
    make_preview,
    plot_battery_temperature,
    plot_parameter,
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


def test_parameter_plot_creates_png_file(tmp_path):
    output_file = tmp_path / "voltage.png"
    plot_parameter(make_data(), "battery_voltage_v", output_file)
    assert output_file.exists()


def test_parameter_plot_skips_non_numeric_samples(tmp_path):
    data = make_data()
    data["battery_voltage_v"] = ["28.0", "not a number"]
    output_file = tmp_path / "voltage.png"
    plot_parameter(data, "battery_voltage_v", output_file)
    assert output_file.exists()


def test_parameter_plot_rejects_unknown_name(tmp_path):
    try:
        plot_parameter(make_data(), "fuel", tmp_path / "x.png")
    except ValueError as error:
        assert "Unknown parameter" in str(error)
    else:
        raise AssertionError("expected ValueError")

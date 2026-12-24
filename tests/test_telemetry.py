import pandas as pd
import pytest

from fdir_rule_engine.telemetry import (
    get_series,
    is_out_of_bounds,
    load_telemetry,
    validate_telemetry,
)


def test_is_out_of_bounds_false_when_inside_range():
    assert is_out_of_bounds(value=25.0, low=0.0, high=50.0) is False


def test_is_out_of_bounds_false_at_boundaries():
    assert is_out_of_bounds(value=0.0, low=0.0, high=50.0) is False
    assert is_out_of_bounds(value=50.0, low=0.0, high=50.0) is False


@pytest.mark.parametrize(
    ("value", "low", "high"),
    [
        pytest.param(-1.0, 0.0, 50.0, id="below-low"),
        pytest.param(51.0, 0.0, 50.0, id="above-high"),
    ],
)
def test_is_out_of_bounds_true_when_outside_range(value, low, high):
    assert is_out_of_bounds(value=value, low=low, high=high) is True


def test_is_out_of_bounds_rejects_inverted_bounds():
    with pytest.raises(ValueError):
        is_out_of_bounds(value=10.0, low=50.0, high=20.0)


def test_sample_file_has_10_rows():
    data = pd.read_csv("data/normal_telemetry.csv")
    assert len(data) == 10


def test_sample_file_has_the_required_columns():
    data = pd.read_csv("data/normal_telemetry.csv")
    assert list(data.columns) == [
        "timestamp",
        "battery_temperature_c",
        "battery_voltage_v",
    ]


def test_sample_timestamps_can_be_read():
    data = pd.read_csv("data/normal_telemetry.csv")
    times = pd.to_datetime(data["timestamp"])
    assert times.is_monotonic_increasing


def test_load_sample_file():
    data = load_telemetry("data/normal_telemetry.csv")
    assert len(data) == 10
    assert data["battery_temperature_c"][0] == 20.0


def test_missing_file_gives_error():
    with pytest.raises(FileNotFoundError):
        load_telemetry("data/this_file_does_not_exist.csv")


def test_broken_csv_gives_error(tmp_path):
    broken_file = tmp_path / "broken.csv"
    broken_file.write_text("a,b\n1,2\n3,4,5,6\n")
    with pytest.raises(ValueError):
        load_telemetry(broken_file)


def make_good_data():
    return pd.DataFrame(
        {
            "timestamp": ["2026-12-08T10:00:00", "2026-12-08T10:01:00"],
            "battery_temperature_c": [20.0, 21.0],
            "battery_voltage_v": [28.0, 27.9],
        }
    )


def test_good_data_passes():
    data = validate_telemetry(make_good_data())
    assert len(data) == 2


def test_timestamps_become_dates():
    data = validate_telemetry(make_good_data())
    assert data["timestamp"][0].hour == 10


def test_missing_column_gives_error():
    data = make_good_data().drop(columns=["battery_voltage_v"])
    with pytest.raises(ValueError):
        validate_telemetry(data)


def test_empty_cell_gives_error():
    data = make_good_data()
    data.loc[0, "battery_temperature_c"] = None
    with pytest.raises(ValueError):
        validate_telemetry(data)


def test_bad_timestamp_gives_error():
    data = make_good_data()
    data.loc[0, "timestamp"] = "yesterday"
    with pytest.raises(ValueError):
        validate_telemetry(data)


def test_text_instead_of_number_gives_error():
    data = make_good_data()
    data["battery_voltage_v"] = ["28.0", "hot"]
    with pytest.raises(ValueError):
        validate_telemetry(data)


def test_no_rows_gives_error():
    data = make_good_data().head(0)
    with pytest.raises(ValueError):
        validate_telemetry(data)


def test_get_voltage():
    series = get_series(make_good_data(), "battery_voltage_v")
    assert list(series.columns) == ["timestamp", "battery_voltage_v"]


def test_values_stay_with_their_timestamps():
    series = get_series(make_good_data(), "battery_temperature_c")
    assert series["timestamp"][1] == "2026-12-08T10:01:00"
    assert series["battery_temperature_c"][1] == 21.0


def test_unknown_parameter_gives_error():
    with pytest.raises(ValueError):
        get_series(make_good_data(), "speed")

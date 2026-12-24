import pandas as pd


def is_out_of_bounds(value: float, low: float, high: float) -> bool:
    if low > high:
        raise ValueError(f"low ({low}) cannot exceed high ({high})")
    return value < low or value > high


def load_telemetry(path: str) -> pd.DataFrame:
    """Read a telemetry CSV file and return it as a table (DataFrame)."""
    return pd.read_csv(path)


REQUIRED_COLUMNS = ["timestamp", "battery_temperature_c", "battery_voltage_v"]
NUMBER_COLUMNS = ["battery_temperature_c", "battery_voltage_v"]


def validate_telemetry(data: pd.DataFrame) -> pd.DataFrame:
    data = data.copy()

    if len(data) == 0:
        raise ValueError("Telemetry has no rows")

    for column in REQUIRED_COLUMNS:
        if column not in data.columns:
            raise ValueError(f"Missing required column: {column}")
        if data[column].isna().any():
            raise ValueError(f"Empty value in column: {column}")

    data["timestamp"] = pd.to_datetime(data["timestamp"])

    for column in NUMBER_COLUMNS:
        data[column] = pd.to_numeric(data[column])

    return data


PARAMETERS = {
    "battery_temperature_c": "Battery temperature (°C)",
    "battery_voltage_v": "Battery voltage (V)",
    "battery_current_a": "Battery current (A)",
    "solar_panel_power_w": "Solar panel power (W)",
    "reaction_wheel_speed_rpm": "Reaction wheel speed (RPM)",
    "comms_link_status": "Comms link status (1 = available, 0 = unavailable)",
}


def get_series(data: pd.DataFrame, name: str) -> pd.DataFrame:
    """Return only the timestamp column and one chosen parameter."""
    if name not in PARAMETERS:
        raise ValueError(
            f"Unknown parameter: {name}. Choose one of: {list(PARAMETERS)}"
        )
    if name not in data.columns:
        raise ValueError(f"Telemetry has no column for {name}")
    return data[["timestamp", name]]

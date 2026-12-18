import pandas as pd


def is_out_of_bounds(value: float, low: float, high: float) -> bool:
    if low > high:
        raise ValueError(f"low ({low}) cannot exceed high ({high})")
    return value < low or value > high


def load_telemetry(path: str) -> pd.DataFrame:
    """Read a telemetry CSV file and return it as a table (DataFrame)."""
    return pd.read_csv(path)

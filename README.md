# FDIR-rule-engine
## Telemetry CSV format

Every telemetry file is a CSV file. The first line is the header. Each next line is one measurement taken at one moment in time.

| Column | Type | Unit | Meaning |
| --- | --- | --- | --- |
| `timestamp` | text | UTC | When the measurement was taken (ISO 8601) |
| `battery_temperature_c` | number | °C | Temperature of the battery |
| `battery_voltage_v` | number | V | Voltage of the battery |

Rules:
* All three columns are required.
* `timestamp` looks like `2026-12-08T10:00:00`, always UTC.
* Rows are ordered by time, oldest first.
* A decimal point is a dot: `21.5`, not `21,5`.
* Empty cells are not allowed (the program reports an error).

Example:

```csv
timestamp,battery_temperature_c,battery_voltage_v
2026-12-08T10:00:00,20.0,28.0
```

The data in `data`/ is simulated (made up for testing), not real spacecraft data.
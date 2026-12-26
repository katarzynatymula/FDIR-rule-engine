# FDIR-rule-engine
Satellite FDIR (Fault Detection, Isolation and Recovery) rule engine –
Introduction to Programming 2026, AGH.

## Setup

```bash
uv sync
```

## Run

```bash
uv run fdir-skeleton data/normal_telemetry.csv
```

It prints how many rows were loaded and the first 5 rows, and saves the plot
`battery_temperature.png`. You can choose another name for the plot:
`uv run fdir-skeleton data/normal_telemetry.csv my_plot.png`.
If the file is missing or wrong, the program prints `Error: ...` and stops.

To plot another parameter over time, add `--parameter NAME` (one of `battery_temperature_c`, `battery_voltage_v`):

```bash
uv run fdir-skeleton data/normal_telemetry.csv voltage.png --parameter battery_voltage_v
```

Parameters you can choose:

| Name | Meaning | Unit |
| --- | --- | --- |
| `battery_temperature_c` | Battery temperature | °C |
| `battery_voltage_v` | Battery voltage | V |
| `battery_current_a` | Battery current | A |
| `solar_panel_power_w` | Solar panel power | W |
| `reaction_wheel_speed_rpm` | Reaction wheel speed | RPM |
| `comms_link_status` | Comms link (1 = available, 0 = unavailable) | — |

Any other name prints `Error: unknown parameter ...` and the program stops.

Usage in short:
1. Run `uv run fdir-skeleton <file.csv>` to load and preview a file (default plot: battery temperature).
2. Add `--parameter NAME` and a plot file name to plot another parameter, e.g. `uv run fdir-skeleton data/normal_telemetry.csv voltage.png --parameter battery_voltage_v`.

Missing or non-numeric samples in the chosen parameter are left out of the plot, so the rest of the data is still shown. If no valid samples are left, the program prints `Error: No valid numeric samples for NAME`.
A parameter that is not in the CSV file prints `Error: Telemetry has no column ...`.

## Tests

```bash
uv run pytest
```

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


## Configurable rules

Edit config/rules.json to change the example limits. See docs/rules.md
for the supported fields and operators.

Run the rules on the first telemetry sample:

    uv run fdir-skeleton rules data/normal_telemetry.csv config/rules.json

True means triggered, False means normal, and None means unknown.
The supplied thresholds are for simulated telemetry only.


## Fault detection

Run the detector on all samples in a telemetry file:

    uv run fdir-skeleton detect data/normal_telemetry.csv config/rules.json
    uv run fdir-skeleton detect data/fault_demo.csv config/rules.json

The detector records an active event when a rule first triggers and a cleared
event when the condition stops. Repeated active samples do not create duplicate
events. Missing or invalid optional measurements are skipped without changing
the active state. The original validator rejects invalid required telemetry.

See docs/fault_events.md for the event fields.
Events are stored in memory during the run, not permanently logged yet.

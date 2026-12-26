# Rule format

Rules are stored in a JSON list. Each rule has these fields:

| Field | Type | Required |
|---|---|---|
| id | string, unique and not empty | yes |
| parameter | string, a supported telemetry column | yes |
| operator | string: >, <, >=, <=, == | yes |
| threshold | finite number | yes |
| severity | string: warning or critical | yes |
| enabled | boolean (default true) | no |
| subsystem | string | no |

Example:

    [
      {
        "id": "BAT_TEMP_HIGH",
        "parameter": "battery_temperature_c",
        "operator": ">",
        "threshold": 40,
        "severity": "critical",
        "enabled": true,
        "subsystem": "power"
      }
    ]

A rule triggers when its comparison is true. When a measurement is missing
or invalid, the result is unknown (not a normal reading).

The limits are illustrative values for simulated telemetry only.

# Fault events

An event is a dictionary containing:

- id: event number, unique within one detection run
- timestamp: timestamp of the telemetry sample
- rule_id: ID of the rule that triggered or cleared
- severity: warning or critical, taken from the rule
- state: active or cleared
- value: measured number (added when the detector records the event)

An active event means that a fault has just started.
A cleared event means that the condition is no longer true.
An unknown measurement must not clear an active fault.

History is kept in a list for one run. Persistent logging is a later feature.

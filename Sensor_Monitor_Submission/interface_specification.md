# Sensor Monitor - Interface Specification

## Project
Sensor Monitor (Simulated)

## Supported sensor identifiers
- voltage
- current
- temperature

## Record fields

| Field | Proposed type | Description |
|---|---|---|
| sample_id | String | Sample identifier |
| timestamp | ISO 8601 timestamp string | Reading timestamp |
| sensor | String | Supported sensor identifier |
| value | Numeric | Sensor reading |
| threshold | Numeric | Reference threshold |
| status | String | Supplied record status |

## Units
- voltage: Volt (V), assumed
- current: Ampere (A), assumed
- temperature: degree Celsius (°C), assumed

The supplied data dictionary does not define units.
These units are engineering assumptions and require confirmation.

## Validation rules
- Required fields must exist.
- Required values must not be empty.
- Sensor identifier must be supported.
- Value and threshold must be numeric.
- Timestamp must be parseable.
- Original input files must remain unchanged.

## Limitations
- Data is simulated; no physical sensor is connected.
- Thresholds are treated as supplied reference values.
- No hardware communication or real-time behaviour is demonstrated.

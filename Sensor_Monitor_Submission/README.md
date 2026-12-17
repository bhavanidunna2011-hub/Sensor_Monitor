# Sensor Monitor (Simulated)

## Objective
Define and demonstrate a software interface for simulated sensor records.

## Tools
- Python
- pandas
- Google Colab

## Input
Supplied CSV practice data and data dictionary.
Original inputs are preserved where available in the input folder.

## Work completed
- Defined a common six-field sensor record.
- Documented proposed data types and assumed measurement units.
- Validated the sample data.
- Tested normal, missing-value and unsupported-sensor cases.
- Saved a validated data output and validation results.

## Validation summary
- Tests recorded: 3
- Passed: 3
- Failed: 0

See tests/validation-results.csv for the recorded results.

## Assumptions and decisions
- Supported sensor identifiers are voltage, current and temperature.
- Units are assumed because the supplied dictionary does not specify them.
- Numeric readings and thresholds are represented as numeric values.
- A threshold comparison is not treated as a safety decision.
- Missing or invalid inputs should be reported, not silently replaced.

## Limitations
- No physical sensor or embedded hardware is connected.
- Inputs are simulated.
- Units and threshold meanings require confirmation from the task owner.
- Results demonstrate software-level checks only.

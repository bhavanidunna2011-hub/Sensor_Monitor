import pandas as pd

REQUIRED_COLUMNS = [
    "sample_id", "timestamp", "sensor",
    "value", "threshold", "status"
]
SUPPORTED_SENSORS = {"voltage", "current", "temperature"}

def validate_data(df):
    errors = []

    missing_columns = [
        col for col in REQUIRED_COLUMNS if col not in df.columns
    ]
    if missing_columns:
        return [f"Missing required columns: {missing_columns}"]

    for idx, row in df.iterrows():
        row_number = idx + 1

        for col in REQUIRED_COLUMNS:
            if pd.isna(row[col]) or str(row[col]).strip() == "":
                errors.append(f"Row {row_number}: Missing {col}")

        sensor = str(row["sensor"]).strip().lower()
        if sensor not in SUPPORTED_SENSORS:
            errors.append(f"Row {row_number}: Unsupported sensor")

        for col in ["value", "threshold"]:
            if pd.isna(pd.to_numeric(row[col], errors="coerce")):
                errors.append(f"Row {row_number}: Invalid {col}")

        if pd.isna(pd.to_datetime(
            row["timestamp"], errors="coerce", utc=True
        )):
            errors.append(f"Row {row_number}: Invalid timestamp")

    return errors

if __name__ == "__main__":
    df = pd.read_csv("../input/practice-data.csv")
    errors = validate_data(df)
    print("Records:", len(df))
    print("Validation errors:", len(errors))
    for error in errors:
        print(error)

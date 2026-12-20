import pandas as pd

RAW_FEATURE_COLUMNS = [
    "Type",
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
]

MODEL_FEATURE_COLUMNS = RAW_FEATURE_COLUMNS + [
    "Temperature Difference [K]",
    "Mechanical Power [W]",
]

def build_features(data: pd.DataFrame) -> pd.DataFrame:
    """Create the exact feature columns expected by the trained model."""
    missing = [column for column in RAW_FEATURE_COLUMNS if column not in data.columns]
    if missing:
        raise ValueError(f"Missing required input columns: {missing}")

    result = data[RAW_FEATURE_COLUMNS].copy()
    result["Temperature Difference [K]"] = (
        result["Process temperature [K]"] - result["Air temperature [K]"]
    )
    result["Mechanical Power [W]"] = (
        result["Torque [Nm]"] * (2 * 3.141592653589793)
        * result["Rotational speed [rpm]"] / 60
    )
    return result[MODEL_FEATURE_COLUMNS]

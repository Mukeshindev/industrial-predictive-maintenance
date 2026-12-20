import pandas as pd
from src.features import build_features

def test_build_features_adds_engineered_columns():
    raw = pd.DataFrame([{
        "Type": "L",
        "Air temperature [K]": 300.0,
        "Process temperature [K]": 310.0,
        "Rotational speed [rpm]": 1500.0,
        "Torque [Nm]": 40.0,
        "Tool wear [min]": 20.0,
    }])
    result = build_features(raw)
    assert "Temperature Difference [K]" in result.columns
    assert "Mechanical Power [W]" in result.columns
    assert result.loc[0, "Temperature Difference [K]"] == 10.0

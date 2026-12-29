"""
End-to-End Preprocessing Pipeline for Regional Energy Telemetry (Airbyte ELT -> ML).
Combines Week 2 Days 1-4: schema/timestamp validation, missing-value imputation,
domain & temporal feature engineering, one-hot encoding, and feature scaling.
"""

from pathlib import Path
from typing import Tuple, Union
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler


NUMERIC_RAW_COLS = ["solar_mw", "wind_mw", "demand_mw", "temp_c"]
ENGINEERED_SCALE_COLS = [
    "solar_mw",
    "wind_mw",
    "demand_mw",
    "temp_c",
    "total_renewable_mw",
    "renewable_share_pct",
    "net_load_mw",
]


def preprocess_energy_data(
    csv_path: Union[str, Path],
    scaler_type: str = "standard",
    return_scaler: bool = False,
) -> Union[pd.DataFrame, Tuple[pd.DataFrame, Union[StandardScaler, MinMaxScaler]]]:
    """
    Load raw energy telemetry CSV synced via Airbyte and return an ML-ready DataFrame.

    Args:
        csv_path: Path to the raw input CSV file (e.g., 'data/sample_dataset.csv').
        scaler_type: 'standard' for StandardScaler (Z-score) or 'minmax' for MinMaxScaler ([0, 1]).
        return_scaler: If True, also returns the fitted scaler instance for inference reuse.

    Returns:
        Processed pandas DataFrame (and optional fitted scaler) with zero nulls,
        engineered domain features, one-hot region columns, and scaled numeric features.
    """
    # 1. Load & validate timestamps
    df = pd.read_csv(csv_path, parse_dates=["timestamp"])
    df = df.dropna(subset=["timestamp"]).drop_duplicates(subset=["timestamp"])
    df = df.sort_values("timestamp").reset_index(drop=True)

    # 2. Missing value handling (median for numeric telemetry, mode for categorical region)
    for col in NUMERIC_RAW_COLS:
        if df[col].isnull().any():
            df[col] = df[col].fillna(df[col].median())

    if "region" in df.columns and df["region"].isnull().any():
        df["region"] = df["region"].fillna(df["region"].mode()[0])

    # 3. Domain & temporal feature engineering
    df["hour"] = df["timestamp"].dt.hour
    df["is_peak_hour"] = df["hour"].between(17, 22).astype(int)
    df["total_renewable_mw"] = (df["solar_mw"] + df["wind_mw"]).round(2)
    df["renewable_share_pct"] = ((df["total_renewable_mw"] / df["demand_mw"]) * 100).round(2)
    df["net_load_mw"] = (df["demand_mw"] - df["total_renewable_mw"]).round(2)

    # 4. Categorical one-hot encoding
    if "region" in df.columns:
        df = pd.get_dummies(df, columns=["region"], prefix="region", dtype=int)

    # 5. Feature scaling
    if scaler_type == "standard":
        scaler = StandardScaler()
        suffix = "std"
    elif scaler_type == "minmax":
        scaler = MinMaxScaler()
        suffix = "minmax"
    else:
        raise ValueError("scaler_type must be 'standard' or 'minmax'")

    scaled_values = scaler.fit_transform(df[ENGINEERED_SCALE_COLS])
    scaled_cols = [f"{col}_{suffix}" for col in ENGINEERED_SCALE_COLS]
    df[scaled_cols] = scaled_values

    assert df.isnull().sum().sum() == 0, "Pipeline validation failed: null values remain!"

    if return_scaler:
        return df, scaler
    return df


if __name__ == "__main__":
    processed_df = preprocess_energy_data("data/sample_dataset.csv", scaler_type="standard")
    print("=== End-to-End Preprocessing Pipeline Verification ===")
    print("Output Shape:", processed_df.shape)
    print("Remaining Nulls:", int(processed_df.isnull().sum().sum()))
    print("Columns:", list(processed_df.columns))
    print("\nSample Output (First 5 Rows):")
    print(processed_df[["timestamp", "hour", "is_peak_hour", "total_renewable_mw", "demand_mw_std"]].head())


import pandas as pd

def transfrom_data(df):

    df = df.copy()

    # Convert datetime columns
    df["request_datetime"] = pd.to_datetime(
        df["request_datetime"], errors="coerce"
    )

    df["completion_datetime"] = pd.to_datetime(
        df["completion_datetime"], errors="coerce"
    )

    # Calculate completion days
    df["completion_days"] = (
        df["completion_datetime"] - df["request_datetime"]
    ).dt.total_seconds() / 86400

    # Calculate pending amount
    df["pending_amount"] = (
        df["maintenance_cost"] - df["paid_amount"]
    )

    # Convert resident name into proper case
    df["resident_name"] = df["resident_name"].str.strip().str.title()

    # Remove duplicate records
    df = df.drop_duplicates(subset=["request_id"])

    # Reset index
    df = df.reset_index(drop=True)

    return df


import pandas as pd

def clean_data(df):

    df = df.copy()

    # Remove extra spaces
    df.columns = df.columns.str.strip()

    # Clean maintenance cost
    df["maintenance_cost"] = (
        df["maintenance_cost"]
        .astype(str)
        .str.replace("₹", "")
        .str.replace(",", "")
        .str.strip()
    )

    df["maintenance_cost"] = pd.to_numeric(
        df["maintenance_cost"],
        errors="coerce"
    )

    # Clean paid amount
    df["paid_amount"] = (
        df["paid_amount"]
        .astype(str)
        .str.replace("₹", "")
        .str.replace(",", "")
        .str.strip()
    )

    df["paid_amount"] = pd.to_numeric(
        df["paid_amount"],
        errors="coerce"
    )

    return df

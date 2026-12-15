import pandas as pd
from config.logger import logger

def validate_data(df):
    df = df.copy()

    valid_request_id = (
            df["request_id"].notna()
            & df["request_id"].ne("")
            & ~df["request_id"].duplicated(keep=False)
        )

    valid_tower = (
            df["tower"]
            .str.fullmatch(r"[A-Z]")
            .fillna(False)
        )

    valid_flat = (
            df["flat_number"].notna()
            & df["flat_number"].astype("string").str.strip().ne("")
        )

    valid_categories = [
            "Plumbing",
            "Electrical",
            "Security",
            "Housekeeping",
            "Elevator",
            "Water Supply"
        ]

    valid_category = df["maintenance_category"].isin(
            valid_categories
        )

    valid_priority = df["priority"].isin([
            "High", "Medium", "Low"
        ])

    valid_status = df["status"].isin([
            "Open", "In Progress", "Completed"
        ])
    valid_cost = (
            df["maintenance_cost"].notna()
            & (df["maintenance_cost"] >= 0)
        )

    valid_paid = (
            df["paid_amount"].notna()
            & (df["paid_amount"] >= 0)
            & (df["paid_amount"] <= df["maintenance_cost"])
        )

    valid_request_date = df["request_datetime"].notna()

    valid_completion_date = (
            df["completion_datetime"].isna()
            | (
                df["completion_datetime"]
                >= df["request_datetime"]
            )
        )

    valid_status_date = (
            (
                df["status"].eq("Completed")
                & df["completion_datetime"].notna()
            )
            |
            (
                df["status"].isin(["Open", "In Progress"])
                & df["completion_datetime"].isna()
            )
        )

    valid_mask = (
            valid_request_id
            & valid_tower
            & valid_flat
            & valid_category
            & valid_priority
            & valid_status
            & valid_cost
            & valid_paid
            & valid_request_date
            & valid_completion_date
            & valid_status_date
        ).fillna(False)


    valid_df = df.loc[valid_mask].copy()

    rejected_df = df.loc[~valid_mask].copy()


    
    
    logger.info(f"valid record {len(valid_df)}")
    logger.warning(f"rejected records {len(rejected_df)}")
    return valid_df



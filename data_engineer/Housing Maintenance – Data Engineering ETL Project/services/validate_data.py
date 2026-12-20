
import pandas as pd
import os

def validate_data(df):

    df = df.copy()

    # Request ID Validation
    valid_id = (
        df["request_id"].notna() &
        df["request_id"].ne("")
    )

    # Resident Name Validation
    valid_name = (
        df["resident_name"].notna() &
        df["resident_name"].ne("")
    )

    # Tower Validation
    valid_tower = df["tower"].str.fullmatch(
        r"[A-Z]",
        na=False
    )

    # Flat Number Validation
    valid_flat = df["flat_number"].str.fullmatch(
        r"\d+",
        na=False
    )

    # Email Validation
    valid_email = df["email"].str.fullmatch(
        r"[^@\s]+@[^@\s]+\.[^@\s]+",
        na=False
    )

    # Mobile Validation
    valid_mobile = df["mobile"].str.fullmatch(
        r"\d{10}",
        na=False
    )

    # Maintenance Category Validation
    valid_category = df["maintenance_category"].isin([
        "Plumbing",
        "Electrical",
        "Security",
        "Housekeeping",
        "Elevator",
        "Water Supply"
    ])

    # Priority Validation
    valid_priority = df["priority"].isin([
        "High",
        "Medium",
        "Low"
    ])

    # Status Validation
    valid_status = df["status"].isin([
        "Open",
        "In Progress",
        "Completed"
    ])

    # Maintenance Cost Validation
    valid_cost = (
        df["maintenance_cost"].notna() &
        df["maintenance_cost"].ge(0)
    )

    # Paid Amount Validation
    valid_paid = (
        df["paid_amount"].notna() &
        df["paid_amount"].ge(0)
    )

    # Payment Validation
    valid_payment = (
        df["paid_amount"] <= df["maintenance_cost"]
    )

    # Request Date Validation
    valid_request_date = df["request_datetime"].notna()

    # Completion Date Validation
    valid_completion_date = (
        df["completion_datetime"].isna() |
        (df["completion_datetime"] >= df["request_datetime"])
    )

    # Completed Status Date Validation
    valid_completed_status = (
        (df["status"] != "Completed") |
        df["completion_datetime"].notna()
    )

    # Duplicate Request ID Validation
    valid_unique_id = ~df["request_id"].duplicated(
        keep=False
    )

    # Final Validation Condition
    valid_condition = (
        valid_id &
        valid_name &
        valid_tower &
        valid_flat &
        valid_email &
        valid_mobile &
        valid_category &
        valid_priority &
        valid_status &
        valid_cost &
        valid_paid &
        valid_payment &
        valid_request_date &
        valid_completion_date &
        valid_completed_status &
        valid_unique_id
    )

    valid_df = df[valid_condition].copy()

    rejected_df = df[~valid_condition].copy()


    os.makedirs("data/rejected", exist_ok=True)
    rejected_df.to_csv(
        "data/rejected_records.csv",
        index=False
    )

    print(f"{len(valid_df)} valid records.")
    print(f"Rejected records : {len(rejected_df)}")

    return valid_df.reset_index(drop=True)

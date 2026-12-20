
import pandas as pd
import numpy as np

def transform_data(df):

    df = df.copy()

    # Outstanding Amount
    df["outstanding_amount"] = (
        df["maintenance_cost"] - df["paid_amount"]
    )

    df["outstanding_amount"] = df["outstanding_amount"].round(2)

    # Payment Status
    conditions = [
        df["paid_amount"] == df["maintenance_cost"],

        df["paid_amount"] == 0,

        df["paid_amount"] < df["maintenance_cost"]
    ]

    values = [
        "Paid",
        "Unpaid",
        "Partially Paid"
    ]

    df["payment_status"] = np.select(
        conditions,
        values,
        default="Unpaid"
    )

    # Resolution Hours
    df["resolution_hours"] = (
        df["completion_datetime"] - df["request_datetime"]
    ).dt.total_seconds() / 3600

    df["resolution_hours"] = df["resolution_hours"].round(2)

    # Request Year
    df["request_year"] = df["request_datetime"].dt.year

    # Request Month
    df["request_month"] = df["request_datetime"].dt.month

    # Request Day
    df["request_day"] = df["request_datetime"].dt.day

    # SLA Status
    sla_conditions = [
        df["priority"] == "High",

        df["priority"] == "Medium",

        df["priority"] == "Low"
    ]

    sla_hours = [24, 48, 72]

    df["sla_limit"] = np.select(
        sla_conditions,
        sla_hours,
        default=np.nan
    )

    sla_conditions = [
        df["completion_datetime"].isna(),

        df["resolution_hours"] <= df["sla_limit"],

        df["resolution_hours"] > df["sla_limit"]
    ]

    sla_values = [
        "Pending",
        "Within SLA",
        "SLA Breached"
    ]

    df["sla_status"] = np.select(
        sla_conditions,
        sla_values,
        default="Pending"
    )

    # Resident Satisfaction
    satisfaction_conditions = [
        df["resident_rating"].between(4, 5),

        df["resident_rating"] == 3,

        df["resident_rating"].between(1, 2)
    ]

    satisfaction_values = [
        "Satisfied",
        "Neutral",
        "Dissatisfied"
    ]

    df["resident_satisfaction"] = np.select(
        satisfaction_conditions,
        satisfaction_values,
        default="Not Rated"
    )

    # Processed Datetime
    df["processed_datetime"] = pd.Timestamp.now()

    df = df.reset_index(drop=True)

    print("Data transformation completed.")

    return df

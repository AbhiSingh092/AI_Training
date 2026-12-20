
import pandas as pd

def clean_data(df):
    df = df.copy()

    df = df.dropna(how="all")

    df.columns = df.columns.str.strip().str.lower()

    # Request ID
    df["request_id"] = df["request_id"].astype("string").str.strip().str.upper()

    # Resident Name
    df["resident_name"] = df["resident_name"].astype("string").str.strip()
    df["resident_name"] = df["resident_name"].str.replace(r"\s+", " ", regex=True)
    df["resident_name"] = df["resident_name"].str.replace(r"[^a-zA-Z\s]", "", regex=True)
    df["resident_name"] = df["resident_name"].str.title()
    df["resident_name"] = df["resident_name"].fillna("Unknown Resident")

    # Tower
    df["tower"] = df["tower"].astype("string").str.strip().str.upper()
    df["tower"] = df["tower"].str.replace("TOWER", "", regex=False).str.strip()

    # Flat Number
    df["flat_number"] = pd.to_numeric(df["flat_number"], errors="coerce")
    df["flat_number"] = df["flat_number"].astype("Int64").astype("string")

    # Email
    df["email"] = df["email"].astype("string").str.strip().str.lower()

    # Mobile
    df["mobile"] = df["mobile"].astype("string").str.replace(
        r"\D", "", regex=True
    )

    df["mobile"] = df["mobile"].apply(
        lambda x: x[2:] if pd.notna(x) and len(x) == 12 and x.startswith("91") else x
    )

    # Maintenance Category
    df["maintenance_category"] = df["maintenance_category"].astype("string").str.strip().str.lower()

    category_mapping = {
        "plumbing": "Plumbing",
        "plumb": "Plumbing",
        "electricity": "Electrical",
        "electrical": "Electrical",
        "security": "Security",
        "housekeeping": "Housekeeping",
        "elevator": "Elevator",
        "water-supply": "Water Supply",
        "water supply": "Water Supply"
    }

    df["maintenance_category"] = df["maintenance_category"].map(category_mapping)

    # Priority
    df["priority"] = df["priority"].astype("string").str.strip().str.title()

    df["priority"] = df["priority"].replace({
        "Urgent": "High"
    })

    df["priority"] = df["priority"].fillna("Medium")

    # Status
    df["status"] = df["status"].astype("string").str.strip().str.title()

    df["status"] = df["status"].replace({
        "In-Progress": "In Progress",
        "Pending": "Open",
        "Closed": "Completed"
    })

    # Datetime Conversion
    df["request_datetime"] = pd.to_datetime(
        df["request_datetime"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    df["completion_datetime"] = pd.to_datetime(
        df["completion_datetime"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    # Currency Cleaning
    numeric_columns = [
        "maintenance_cost",
        "paid_amount"
    ]

    for column in numeric_columns:
        df[column] = df[column].astype("string").str.replace(
            r"[₹,]", "", regex=True
        )

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Missing Paid Amount
    df["paid_amount"] = df["paid_amount"].fillna(0)

    # Resident Rating
    df["resident_rating"] = pd.to_numeric(
        df["resident_rating"],
        errors="coerce"
    )

    df.loc[
        ~df["resident_rating"].between(1, 5),
        "resident_rating"
    ] = None

    # Duplicate Removal
    duplicate_count = df.duplicated().sum()

    df = df.drop_duplicates()

    df = df.reset_index(drop=True)

    print(f"Removed {duplicate_count} duplicate records.")
    print("Data cleaning completed.")

    return df


import pandas as pd

def clean_data(products, retailers, sales, inventory):

    products = products.copy()
    retailers = retailers.copy()
    sales = sales.copy()
    inventory = inventory.copy()

    # PRODUCTS CLEANING

    products.columns = products.columns.str.strip().str.lower()

    products = products.replace(r"^\s*$", pd.NA, regex=True)

    products["product_id"] = products["product_id"].str.strip().str.upper()

    products["product_name"] = products["product_name"].str.strip().str.title()

    products["category"] = products["category"].str.strip().str.title()

    products["manufacturing_location"] = products["manufacturing_location"].str.strip().str.title()

    products["status"] = products["status"].str.strip().str.title()

    numeric_columns = [
        "weight_grams",
        "cost_price",
        "selling_price"
    ]

    for column in numeric_columns:
        products[column] = pd.to_numeric(
            products[column],
            errors="coerce"
        )


    # RETAILERS CLEANING

    retailers.columns = retailers.columns.str.strip().str.lower()

    retailers = retailers.replace(r"^\s*$", pd.NA, regex=True)

    retailers["retailer_id"] = retailers["retailer_id"].str.strip().str.upper()

    retailers["retailer_name"] = retailers["retailer_name"].str.strip().str.title()

    retailers["retailer_type"] = retailers["retailer_type"].str.strip().str.title()

    retailers["city"] = retailers["city"].str.strip().str.title()

    retailers["state"] = retailers["state"].str.strip().str.title()

    retailers["region"] = retailers["region"].str.strip().str.title()

    retailers["contact_number"] = retailers["contact_number"].str.replace(
        r"\D", "", regex=True
    )

    retailers["registration_date"] = pd.to_datetime(
        retailers["registration_date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    retailers["status"] = retailers["status"].str.strip().str.title()


    # SALES CLEANING

    sales.columns = sales.columns.str.strip().str.lower()

    sales = sales.replace(r"^\s*$", pd.NA, regex=True)

    sales["sales_id"] = sales["sales_id"].str.strip().str.upper()

    sales["product_id"] = sales["product_id"].str.strip().str.upper()

    sales["retailer_id"] = sales["retailer_id"].str.strip().str.upper()

    sales["sales_date"] = pd.to_datetime(
        sales["sales_date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

    numeric_columns = [
        "quantity",
        "unit_price",
        "discount_percentage"
    ]

    for column in numeric_columns:
        sales[column] = pd.to_numeric(
            sales[column],
            errors="coerce"
        )

    sales["payment_mode"] = sales["payment_mode"].str.strip().str.title()

    sales["payment_status"] = sales["payment_status"].str.strip().str.title()


    # INVENTORY CLEANING

    inventory.columns = inventory.columns.str.strip().str.lower()

    inventory = inventory.replace(r"^\s*$", pd.NA, regex=True)

    inventory["inventory_id"] = inventory["inventory_id"].str.strip().str.upper()

    inventory["product_id"] = inventory["product_id"].str.strip().str.upper()

    inventory["warehouse_name"] = inventory["warehouse_name"].str.strip().str.title()

    inventory["warehouse_city"] = inventory["warehouse_city"].str.strip().str.title()

    numeric_columns = [
        "opening_stock",
        "received_stock",
        "dispatched_stock",
        "damaged_stock",
        "reorder_level"
    ]

    for column in numeric_columns:
        inventory[column] = pd.to_numeric(
            inventory[column],
            errors="coerce"
        )

    inventory["last_updated"] = pd.to_datetime(
        inventory["last_updated"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )


    print("\n All Four Datasets Cleaned Successfully.")

    return products, retailers, sales, inventory

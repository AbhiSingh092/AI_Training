
import pandas as pd
import numpy as np
import os

def validate_data(products, retailers, sales, inventory):

    products = products.copy()
    retailers = retailers.copy()
    sales = sales.copy()
    inventory = inventory.copy()


    # PRODUCTS VALIDATION

    valid_product_id = products["product_id"].str.fullmatch(
        r"P\d{3}", na=False
    )

    valid_product_name = (
        products["product_name"].notna() &
        products["product_name"].ne("")
    )

    valid_weight = products["weight_grams"] > 0

    valid_cost_price = products["cost_price"] > 0

    valid_selling_price = (
        products["selling_price"] >= products["cost_price"]
    )

    valid_product_status = products["status"].isin([
        "Active", "Inactive"
    ])

    valid_unique_product_id = ~products["product_id"].duplicated(
        keep=False
    )

    valid_product_condition = (
        valid_product_id &
        valid_product_name &
        valid_weight &
        valid_cost_price &
        valid_selling_price &
        valid_product_status &
        valid_unique_product_id
    )

    valid_products = products[valid_product_condition].copy()

    rejected_products = products[~valid_product_condition].copy()

    rejected_products.to_csv(
        "data/rejected/rejected_products.csv",
        index=False
    )


    # RETAILERS VALIDATION

    valid_retailer_id = retailers["retailer_id"].str.fullmatch(
        r"R\d{3}", na=False
    )

    valid_retailer_name = (
        retailers["retailer_name"].notna() &
        retailers["retailer_name"].ne("")
    )

    valid_contact = retailers["contact_number"].str.fullmatch(
        r"\d{10}", na=False
    )

    valid_region = retailers["region"].isin([
        "North", "South", "East", "West"
    ])

    valid_registration_date = retailers["registration_date"].notna()

    valid_city = retailers["city"].notna()

    valid_state = retailers["state"].notna()

    valid_unique_retailer_id = ~retailers["retailer_id"].duplicated(
        keep=False
    )

    valid_retailer_condition = (
        valid_retailer_id &
        valid_retailer_name &
        valid_contact &
        valid_region &
        valid_registration_date &
        valid_city &
        valid_state &
        valid_unique_retailer_id
    )

    valid_retailers = retailers[valid_retailer_condition].copy()

    rejected_retailers = retailers[~valid_retailer_condition].copy()

    rejected_retailers.to_csv(
        "data/rejected/rejected_retailers.csv",
        index=False
    )


    # SALES VALIDATION

    valid_sales_id = (
        sales["sales_id"].notna() &
        sales["sales_id"].ne("")
    )

    valid_unique_sales_id = ~sales["sales_id"].duplicated(
        keep=False
    )

    valid_product_reference = sales["product_id"].isin(
        valid_products["product_id"]
    )

    valid_retailer_reference = sales["retailer_id"].isin(
        valid_retailers["retailer_id"]
    )

    valid_quantity = sales["quantity"] > 0

    valid_unit_price = sales["unit_price"] > 0

    valid_discount = sales["discount_percentage"].between(0, 100)

    valid_sales_date = (
        sales["sales_date"].notna() &
        (sales["sales_date"] <= pd.Timestamp.now())
    )

    valid_payment_mode = sales["payment_mode"].isin([
        "Cash", "Upi", "Card", "Credit"
    ])

    valid_payment_status = sales["payment_status"].isin([
        "Paid", "Pending"
    ])

    valid_sales_condition = (
        valid_sales_id &
        valid_unique_sales_id &
        valid_product_reference &
        valid_retailer_reference &
        valid_quantity &
        valid_unit_price &
        valid_discount &
        valid_sales_date &
        valid_payment_mode &
        valid_payment_status
    )

    valid_sales = sales[valid_sales_condition].copy()

    rejected_sales = sales[~valid_sales_condition].copy()

    rejected_sales.to_csv(
        "data/rejected/rejected_sales.csv",
        index=False
    )


    # INVENTORY VALIDATION

    valid_inventory_id = (
        inventory["inventory_id"].notna() &
        inventory["inventory_id"].ne("")
    )

    valid_unique_inventory_id = ~inventory["inventory_id"].duplicated(
        keep=False
    )

    valid_inventory_product = inventory["product_id"].isin(
        valid_products["product_id"]
    )

    valid_stock = (
        inventory["opening_stock"].ge(0) &
        inventory["received_stock"].ge(0) &
        inventory["dispatched_stock"].ge(0) &
        inventory["damaged_stock"].ge(0)
    )

    valid_warehouse = (
        inventory["warehouse_name"].notna() &
        inventory["warehouse_name"].ne("")
    )

    valid_reorder_level = inventory["reorder_level"] > 0

    valid_inventory_date = inventory["last_updated"].notna()

    available_stock = (
        inventory["opening_stock"] +
        inventory["received_stock"]
    )

    valid_dispatch = (
        inventory["dispatched_stock"] +
        inventory["damaged_stock"] <= available_stock
    )

    valid_inventory_condition = (
        valid_inventory_id &
        valid_unique_inventory_id &
        valid_inventory_product &
        valid_stock &
        valid_warehouse &
        valid_reorder_level &
        valid_inventory_date &
        valid_dispatch
    )

    valid_inventory = inventory[valid_inventory_condition].copy()

    rejected_inventory = inventory[~valid_inventory_condition].copy()

    rejected_inventory.to_csv(
        "data/rejected/rejected_inventory.csv",
        index=False
    )


    print("\n Products Valid Records:", len(valid_products))
    print(" Products Rejected Records:", len(rejected_products))

    print("\n Retailers Valid Records:", len(valid_retailers))
    print(" Retailers Rejected Records:", len(rejected_retailers))

    print("\n Sales Valid Records:", len(valid_sales))
    print(" Sales Rejected Records:", len(rejected_sales))

    print("\n Inventory Valid Records:", len(valid_inventory))
    print(" Inventory Rejected Records:", len(rejected_inventory))

    print("\n Data Validation Completed.")

    return (
        valid_products.reset_index(drop=True),
        valid_retailers.reset_index(drop=True),
        valid_sales.reset_index(drop=True),
        valid_inventory.reset_index(drop=True)
    )

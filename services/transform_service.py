
import pandas as pd
import numpy as np


def transform_data(products, retailers, sales, inventory):

    products = products.copy()
    retailers = retailers.copy()
    sales = sales.copy()
    inventory = inventory.copy()

    # Sales Transformation

    sales = sales.merge(
        products[["product_id", "cost_price"]],
        on="product_id",
        how="inner"
    )

    sales["gross_amount"] = sales["quantity"] * sales["unit_price"]

    sales["discount_amount"] = (
        sales["gross_amount"] * sales["discount_percentage"] / 100
    )

    sales["net_amount"] = (
        sales["gross_amount"] - sales["discount_amount"]
    )

    sales["total_cost"] = sales["quantity"] * sales["cost_price"]

    sales["profit"] = sales["net_amount"] - sales["total_cost"]

    sales["profit_margin"] = (
        sales["profit"] / sales["net_amount"].replace(0, np.nan) * 100
    ).fillna(0)

    sales["sales_month"] = sales["sales_date"].dt.month
    sales["sales_year"] = sales["sales_date"].dt.year
    sales["sales_quarter"] = sales["sales_date"].dt.quarter

    # Inventory Transformation

    inventory = inventory.merge(
        products[["product_id", "cost_price"]],
        on="product_id",
        how="inner"
    )

    inventory["available_stock"] = (
        inventory["opening_stock"] + inventory["received_stock"]
    )

    inventory["closing_stock"] = (
        inventory["available_stock"]
        - inventory["dispatched_stock"]
        - inventory["damaged_stock"]
    )

    inventory["inventory_value"] = (
        inventory["closing_stock"] * inventory["cost_price"]
    )

    inventory["stock_status"] = np.select(
        [
            inventory["closing_stock"] == 0,
            inventory["closing_stock"] <= inventory["reorder_level"]
        ],
        [
            "Out of Stock",
            "Low Stock"
        ],
        default="Available"
    )

    # Consolidated Sales

    consolidated_sales = sales.merge(
        products[["product_id", "product_name", "category"]],
        on="product_id",
        how="inner"
    )

    consolidated_sales = consolidated_sales.merge(
        retailers[[
            "retailer_id", "retailer_name", "city", "state", "region"
        ]],
        on="retailer_id",
        how="inner"
    )

    consolidated_sales = consolidated_sales[[
        "sales_id", "product_id", "product_name", "category",
        "retailer_id", "retailer_name", "city", "state", "region",
        "sales_date", "quantity", "unit_price", "cost_price",
        "gross_amount", "discount_amount", "net_amount",
        "total_cost", "profit", "profit_margin", "payment_status"
    ]]

    # Consolidated Inventory

    consolidated_inventory = inventory.merge(
        products[["product_id", "product_name", "category"]],
        on="product_id",
        how="inner"
    )

    consolidated_inventory = consolidated_inventory[[
        "inventory_id", "product_id", "product_name", "category",
        "warehouse_name", "warehouse_city", "opening_stock",
        "received_stock", "dispatched_stock", "damaged_stock",
        "closing_stock", "reorder_level", "inventory_value",
        "stock_status"
    ]]

    print("\nSales Transformation Completed")
    print("Inventory Transformation Completed")
    print("Data Consolidation Completed")

    return sales, inventory, consolidated_sales, consolidated_inventory

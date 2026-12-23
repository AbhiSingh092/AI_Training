
import pandas as pd

def explore_data(products, retailers, sales, inventory):

    print("\n========== PRODUCTS DATA ==========")

    print("\n First 5 Records:")
    print(products.head())

    print("\n Last 5 Records:")
    print(products.tail())

    print("\n Dataset Shape:")
    print(products.shape)

    print("\n Column Names:")
    print(products.columns)

    print("\n Data Types:")
    print(products.dtypes)

    print("\n Info:")
    products.info()

    print("\n Statistical Summary:")
    print(products.describe())

    print("\n Missing Values:")
    print(products.isna().sum())

    print("\n Duplicates:")
    print(products.duplicated().sum())

    print("\n Unique Categories:")
    print(products["category"].unique())

    print("\n Category-wise Count:")
    print(products["category"].value_counts())

    print("\n Average Selling Price:")
    print(products["selling_price"].mean())


    print("\n========== RETAILERS DATA ==========")

    print("\n First 5 Records:")
    print(retailers.head())

    print("\n Last 5 Records:")
    print(retailers.tail())

    print("\n Dataset Shape:")
    print(retailers.shape)

    print("\n Column Names:")
    print(retailers.columns)

    print("\n Data Types:")
    print(retailers.dtypes)

    print("\n Info:")
    retailers.info()

    print("\n Statistical Summary:")
    print(retailers.describe())

    print("\n Missing Values:")
    print(retailers.isna().sum())

    print("\n Duplicates:")
    print(retailers.duplicated().sum())

    print("\n Unique Retailer Types:")
    print(retailers["retailer_type"].unique())

    print("\n Region-wise Count:")
    print(retailers["region"].value_counts())

    print("\n City-wise Count:")
    print(retailers["city"].value_counts())


    print("\n========== SALES DATA ==========")

    print("\n First 5 Records:")
    print(sales.head())

    print("\n Last 5 Records:")
    print(sales.tail())

    print("\n Dataset Shape:")
    print(sales.shape)

    print("\n Column Names:")
    print(sales.columns)

    print("\n Data Types:")
    print(sales.dtypes)

    print("\n Info:")
    sales.info()

    print("\n Statistical Summary:")
    print(sales.describe())

    print("\n Missing Values:")
    print(sales.isna().sum())

    print("\n Duplicates:")
    print(sales.duplicated().sum())

    print("\n Unique Payment Modes:")
    print(sales["payment_mode"].unique())

    print("\n Payment Mode-wise Count:")
    print(sales["payment_mode"].value_counts())

    print("\n Payment Status-wise Count:")
    print(sales["payment_status"].value_counts())


    print("\n========== INVENTORY DATA ==========")

    print("\n First 5 Records:")
    print(inventory.head())

    print("\n Last 5 Records:")
    print(inventory.tail())

    print("\n Dataset Shape:")
    print(inventory.shape)

    print("\n Column Names:")
    print(inventory.columns)

    print("\n Data Types:")
    print(inventory.dtypes)

    print("\n Info:")
    inventory.info()

    print("\n Statistical Summary:")
    print(inventory.describe())

    print("\n Missing Values:")
    print(inventory.isna().sum())

    print("\n Duplicates:")
    print(inventory.duplicated().sum())

    print("\n Unique Warehouse Names:")
    print(inventory["warehouse_name"].unique())

    print("\n Warehouse-wise Count:")
    print(inventory["warehouse_name"].value_counts())

    print("\n Exploration Completed Successfully.")

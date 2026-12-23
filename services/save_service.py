
def save_data(products, retailers, sales, inventory,
              consolidated_sales, consolidated_inventory):

    # Save Cleaned Data

    products.to_csv("data/cleaned/cleaned_products.csv", index=False)
    retailers.to_csv("data/cleaned/cleaned_retailers.csv", index=False)
    sales.to_csv("data/cleaned/cleaned_sales.csv", index=False)
    inventory.to_csv("data/cleaned/cleaned_inventory.csv", index=False)

    # Save Consolidated Data

    consolidated_sales.to_csv(
        "data/consolidated/consolidated_sales.csv",
        index=False
    )

    consolidated_inventory.to_csv(
        "data/consolidated/consolidated_inventory.csv",
        index=False
    )

    print("\nAll datasets saved successfully!")


from config.database import engine


def load_data(products, retailers, sales, inventory,
              consolidated_sales, consolidated_inventory):

    products.to_sql(
        "products", con=engine, if_exists="replace", index=False
    )

    retailers.to_sql(
        "retailers", con=engine, if_exists="replace", index=False
    )

    sales.to_sql(
        "sales", con=engine, if_exists="replace", index=False
    )

    inventory.to_sql(
        "inventory", con=engine, if_exists="replace", index=False
    )

    consolidated_sales.to_sql(
        "consolidated_sales", con=engine, if_exists="replace", index=False
    )

    consolidated_inventory.to_sql(
        "consolidated_inventory", con=engine, if_exists="replace", index=False
    )

    print("\nAll datasets loaded successfully into MySQL!")

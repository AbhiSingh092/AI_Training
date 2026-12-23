
import pandas as pd

def extract_data():

    products = pd.read_csv("data/products.csv")

    retailers = pd.read_csv("data/retailers.csv")

    sales = pd.read_csv("data/sales.csv")

    inventory = pd.read_csv("data/inventory.csv")

    print("\n Products Data Extracted:", len(products))
    print("\n Retailers Data Extracted:", len(retailers))
    print("\n Sales Data Extracted:", len(sales))
    print("\n Inventory Data Extracted:", len(inventory))

    return products, retailers, sales, inventory

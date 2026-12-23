
from services.extract_service import extract_data
from services.explore_service import explore_data
from services.clean_service import clean_data
from services.validate_service import validate_data
from services.transform_service import transform_data
from services.save_service import save_data
from services.load_service import load_data


# Step 1: Extract Data

products, retailers, sales, inventory = extract_data()


# Step 2: Explore Data

explore_data(products, retailers, sales, inventory)


# Step 3: Clean Data

products, retailers, sales, inventory = clean_data(
    products, retailers, sales, inventory
)


# Step 4: Validate Data

products, retailers, sales, inventory = validate_data(
    products, retailers, sales, inventory
)


# Step 5: Transform Data

sales, inventory, consolidated_sales, consolidated_inventory = transform_data(
    products, retailers, sales, inventory
)


# Step 6: Save Data

save_data(
    products, retailers, sales, inventory,
    consolidated_sales, consolidated_inventory
)


# Step 7: Load Data

load_data(
    products, retailers, sales, inventory,
    consolidated_sales, consolidated_inventory
)


print("\nCadbury ETL Pipeline Completed Successfully!")

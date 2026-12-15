import pandas as pd
import numpy as np

from config.database import engine
from config.logger import logger
from services.extract_data import extract_data
from services.explore_data import explore_data
from services.clean_data import clean_data
from services.validate_data import validate_data
from services.transform_data import transfrom_data
from services.load_data import load_data
from services.save_data import save_data


file_path = "data/housing_maintenance_raw.csv"
df = extract_data(file_path)

#explore_data(df)


clean_df = clean_data(df)
if clean_df.empty:
    print("no clean data aviable")
print("clean data \n", clean_df)

valid_df = validate_data(clean_df)
if valid_df.empty:
    print("no valid record aviable")

print("valid data \n", valid_df)

trans_df = transfrom_data(valid_df)
if trans_df.empty:
    print("no transfrom data")
print("transform data \n", trans_df)
save_data(trans_df)
load_data(trans_df)

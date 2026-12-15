import pandas as pd
from config.logger import logger

def save_data(df):
    df.to_csv(
        "data/cleaned_housing.csv", index=False
    )
    logger.info("cleaned csv file created")
    print(" clean data file created")

    
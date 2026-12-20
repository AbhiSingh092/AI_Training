import pandas as pd
import os
from config.logging import logger

def save_data(df):

    os.makedirs("data/cleaned", exist_ok=True)

    df.to_csv(
        "data/cleaned_maintenance.csv",
        index=False
    )

    logger.info("Successfully added Clean Csv")
    print("\n Clean CSV saved")

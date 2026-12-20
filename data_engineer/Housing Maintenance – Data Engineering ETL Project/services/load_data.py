
import pandas as pd
from config.database import engine

def load_data(df):

    df.to_sql(
        name="maintenance_requests",

        con=engine,
        if_exists="append",
        index=False,
        chunksize=100
    )

    print("\n Data loaded into MySQL successfully.")

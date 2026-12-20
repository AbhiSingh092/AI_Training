
from services.extract_data import extract_data
from services.clean_data import clean_data
from services.explore_data import explore_data
from services.validate_data import validate_data
from services.transfrom_data import transform_data
from services.save_data import save_data
from services.load_data import load_data

from sqlalchemy.exc import OperationalError


def main():

    try:
        print("\nHousing Maintenance ETL Pipeline Started")

        df = extract_data("data/housing_maintenance_raw.csv")

        explore_data(df)

        cleaned_df = clean_data(df)

        validated_df = validate_data(cleaned_df)

        if validated_df.empty:
            print("No valid records found.")
            return None

        transformed_df = transform_data(validated_df)

        save_data(transformed_df)

        try:
            load_data(transformed_df)

        except OperationalError as exc:
            print("Database loading failed.")
            print(exc)
            print("Data saved to CSV, but database loading failed.")
            return transformed_df

        print("\nETL Pipeline Completed Successfully")

        return transformed_df

    except FileNotFoundError:
        print("CSV file not found.")

    except Exception as exc:
        print("ETL Pipeline Failed.")
        print(exc)
        raise


if __name__ == "__main__":
    main()

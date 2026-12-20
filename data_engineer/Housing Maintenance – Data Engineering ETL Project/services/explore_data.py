
import pandas as pd

def explore_data(df):
    print("\n First 5 Records : ")
    print(df.head())

    print("\n Last 5 Records : ")
    print(df.tail())

    print("\n Dataset Shape : ")
    print(df.shape)

    print("\n Column Names : ")
    print(df.columns)

    print("\n Dataset DataTypes : ")
    print(df.dtypes)

    print("\n Info : ")
    df.info()

    print("\n Statistical Summary : ")
    print(df.describe())

    print("\n Missing Values : ")
    print(df.isna().sum())

    print("\n Duplicates : ")
    print(df.duplicated().sum())

    print("\n Unique Maintenance Categories : ")
    print(df["maintenance_category"].unique())

    print("\n Unique Priorities : ")
    print(df["priority"].unique())

    print("\n Unique Status : ")
    print(df["status"].unique())

    print("\n Tower-wise Count : ")
    print(df["tower"].value_counts())

    print("\n Category-wise Count : ")
    print(df["maintenance_category"].value_counts())

    print("\n Status-wise Count : ")
    print(df["status"].value_counts())

    print("\n Priority-wise Count : ")
    print(df["priority"].value_counts())

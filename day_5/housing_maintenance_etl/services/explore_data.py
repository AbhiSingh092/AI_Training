def explore_data(df):
    print("\nDataset load karna:")

    print("\nFirst 5 records:")
    print(df.head())
    print("\nLast 5 records:")
    print(df.tail())
    print("\nTotal rows and columns")
    print(df.shape)
    print("\nColumn names and data types")
    print(df.info())
    print("\nnull values:")
    print(df.isna().sum())
    print("\nstatistics:")
    print(df.describe())


import pandas as pd
# Load files
product = pd.read_excel("product_details.xlsx")
retail1 = pd.read_excel("retail_data1.xlsx")
retail2 = pd.read_excel("retail_data2.xlsx")

# Function for profiling
def profile_data(df, name):
    print("\n" + "="*50)
    print(f"Dataset: {name}")
    print("="*50)

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns)

    print("\nData Types:")
    print(df.dtypes)

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicates:")
    print(df.duplicated().sum())

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nStatistics:")
    print(df.describe(include='all'))

# Profile each dataset
profile_data(product, "product_details")
profile_data(retail1, "retail_data1")
profile_data(retail2, "retail_data2")
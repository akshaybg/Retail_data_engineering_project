import pandas as pd

# Load datasets
retail = pd.read_csv("cleaned_retail.csv")
product = pd.read_excel("product_details.xlsx")

# Display column names
print("Retail Columns:")
print(retail.columns.tolist())

print("\nProduct Columns:")
print(product.columns.tolist())

# Merge datasets
final_df = retail.merge(
    product,
    on="product_id",
    how="left",
    suffixes=("_retail", "_product")
)

# Display columns after merge
print("\nColumns After Merge:")
print(final_df.columns.tolist())

# ===== CHECK WHICH PRICE COLUMN EXISTS =====

if "price_retail" in final_df.columns:
    price_col = "price_retail"
elif "price" in final_df.columns:
    price_col = "price"
else:
    raise Exception(
        f"Price column not found. Available columns: {final_df.columns.tolist()}"
    )

# Create Revenue
final_df["Revenue"] = (
    final_df["quantity"] *
    final_df[price_col]
)

# Create Discount Amount
final_df["Discount_Amount"] = (
    final_df["Revenue"] *
    final_df["discount"]
)

# Create Net Revenue
final_df["Net_Revenue"] = (
    final_df["Revenue"] -
    final_df["Discount_Amount"]
)

# Convert Date
final_df["transaction_date"] = pd.to_datetime(
    final_df["transaction_date"],
    errors="coerce"
)

# Create Date Features
final_df["Year"] = final_df["transaction_date"].dt.year
final_df["Month"] = final_df["transaction_date"].dt.month_name()
final_df["Quarter"] = final_df["transaction_date"].dt.quarter

# Save Curated Dataset
final_df.to_csv(
    "curated_data.csv",
    index=False
)

print("\ncurated_data.csv created successfully!")
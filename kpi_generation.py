import pandas as pd
df = pd.read_csv("curated_data.csv")
total_revenue = df["Net_Revenue"].sum()
print("Total Revenue:", total_revenue)
revenue_by_category = (
    df.groupby("category_retail")["Net_Revenue"]
    .sum()
    .reset_index()
)
print(revenue_by_category)
revenue_by_category.to_csv(
    "revenue_by_category.csv",
    index=False
)
revenue_by_city = (
    df.groupby("city")["Net_Revenue"]
    .sum()
    .reset_index()
)
best_products = (
    df.groupby("product_name_retail")["quantity"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
total_orders = df["transaction_id"].nunique()

print(f"total orders:{total_orders}")
total_customers = df["customer_id"].nunique()

print(f"total customers:{total_customers}")
aov = total_revenue / total_orders
print(f"average order value:{aov}")
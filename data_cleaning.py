import pandas as pd
product=pd.read_excel("product_details.xlsx")
retail1 = pd.read_excel("retail_data1.xlsx")
retail2 = pd.read_excel("retail_data2.xlsx")
retail = pd.concat([retail1, retail2], ignore_index=True)
# print(retail.columns.tolist())
retail.drop_duplicates(inplace=True)
retail['price'] = retail['price'].fillna(
    retail['price'].median()
)
retail['quantity'] = retail['quantity'].fillna(1)
retail = retail[retail['quantity'] > 0]
retail['product_name'] = (
    retail['product_name']
    .str.strip()
    .str.title()
)
retail['transaction_date'] = pd.to_datetime(
    retail['transaction_date'],
    errors='coerce'
)
import hashlib

def hash_email(email):
    return hashlib.sha256(
        str(email).encode()
    ).hexdigest()

retail['email'] = retail['email'].apply(hash_email)
def mask_phone(phone):
    phone = str(phone)
    return "*"*(len(phone)-4) + phone[-4:]

retail['phone'] = retail['phone'].apply(mask_phone)
retail.to_csv(
    "cleaned_retail.csv",
    index=False
)
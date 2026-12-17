"""Online orders by loyalty tier: what a blank key matches in pandas."""

import pandas as pd

orders = pd.read_csv("data/synthetic/orders.csv")
customers = pd.read_csv("data/raw/customers_raw.csv")
print("Orders with no customer_id:", int(orders["customer_id"].isna().sum()))
print(customers[customers["customer_id"].isna()].to_string())

joined = orders.merge(customers, on="customer_id", how="left",
                      validate="many_to_one", indicator=True)  # fmt: skip
print("Rows:", len(joined), "|", joined["_merge"].value_counts().to_dict())
tiers = joined["loyalty_tier"].fillna("(no member)")
print("Orders by tier:", tiers.value_counts().to_dict())

# A primary key is never missing: remove the placeholder before joining.
members = customers.dropna(subset=["customer_id"])
joined = orders.merge(members, on="customer_id", how="left",
                      validate="many_to_one", indicator=True)  # fmt: skip
print("Rows:", len(joined), "|", joined["_merge"].value_counts().to_dict())
tiers = joined["loyalty_tier"].fillna("(no member)")
print("Orders by tier:", tiers.value_counts().to_dict())

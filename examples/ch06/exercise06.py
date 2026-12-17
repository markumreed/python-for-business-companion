"""Exercise 6: predict each printed line before running this program."""

import pandas as pd

sample = pd.read_csv("data/small/sales_sample.csv")

kitchen = sample[sample["category"] == "Kitchen"]
print(len(kitchen), kitchen["transaction_id"].nunique(), kitchen["quantity"].sum())

members = sample[sample["customer_id"].notna()]
print(len(members), members["customer_id"].nunique())

large = sample[(sample["unit_price"] >= 100) | (sample["quantity"] > 1)]
print(large["line_id"].tolist())

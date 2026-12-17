"""Exercise 5: predict each printed line before running this program."""

import pandas as pd

lines = pd.DataFrame({
    "transaction_id": ["T1", "T1", "T2", "T3", "T3", "T3", "T4"],
    "category": ["Kitchen", "Storage", "Kitchen", "Kitchen", "Storage", "Storage",
                 "Kitchen"],
    "net_sales": [30.0, 20.0, 40.0, 10.0, 25.0, 50.0, 0.0],  # T4's line was returned
})  # fmt: skip
print(lines["net_sales"].mean(),
      lines.groupby("transaction_id")["net_sales"].sum().mean())  # fmt: skip
by_category = lines.groupby("category")["transaction_id"].nunique()
print(by_category.to_dict(), by_category.sum(), lines["transaction_id"].nunique())
table = pd.pivot_table(lines, values="net_sales", index="category")
print(table["net_sales"].to_dict())

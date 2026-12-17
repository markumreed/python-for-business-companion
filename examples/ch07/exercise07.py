"""Exercise 7: predict each printed line before running this program."""

import pandas as pd

lines = pd.DataFrame({
    "line_id": ["L1", "L2", "L2", "L3", "L4", "L5"],
    "transaction_id": ["T1", "T1", "T1", "T2", "T3", "T3"],
    "customer_id": ["C7", "C7", "C7", None, "C7", None],
    "net_sales": [20.0, 35.0, 35.0, None, 15.0, 10.0],
})
print(lines.duplicated().sum(), lines["transaction_id"].duplicated().sum(),
      lines["customer_id"].duplicated().sum())  # fmt: skip
print(len(lines.dropna()), len(lines.drop_duplicates()),
      len(lines.drop_duplicates(subset="customer_id")))  # fmt: skip
print(lines["net_sales"].sum(), round(lines["net_sales"].fillna(0).mean(), 2),
      lines["net_sales"].mean())  # fmt: skip

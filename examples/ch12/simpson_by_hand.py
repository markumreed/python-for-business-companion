"""The master example: two suppliers, two order types, and a reversal."""

import pandas as pd

example = pd.read_csv("data/small/supplier_on_time_example.csv")
print(example.to_string(index=False))

# Within each order type: on-time orders divided by that type's orders.
example["rate"] = example["on_time"] / example["orders"]
within = example.pivot_table(index="supplier", columns="order_type", values="rate")
print(within.round(3).to_string())

# Overall: all of a supplier's on-time orders divided by all of its orders.
totals = example.groupby("supplier")[["on_time", "orders"]].sum()
totals["overall"] = totals["on_time"] / totals["orders"]
totals["priority_share"] = (
    example[example["order_type"] == "Priority"].set_index("supplier")["orders"]
    / totals["orders"]
)
print(totals.round(3).to_string())

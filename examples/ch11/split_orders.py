"""A self-join: which suppliers ship parts of the same online order?"""

import pandas as pd

shipments = pd.read_csv("data/clean/shipments_clean.csv")
legs = shipments[["order_id", "supplier_id"]]

# Predicted rows: an order with k shipments pairs each with each, k * k rows.
per_order = legs.groupby("order_id").size()
print("Predicted rows:", int((per_order**2).sum()))

pairs = legs.merge(legs, on="order_id", suffixes=("_a", "_b"))
print("Rows after the self-join:", len(pairs))

# Keep each pair once, and never a shipment paired with itself.
pairs = pairs[pairs["supplier_id_a"] < pairs["supplier_id_b"]]
print("Supplier pairs within orders:", len(pairs),
      "| split orders:", pairs["order_id"].nunique())  # fmt: skip
counts = pairs.groupby(["supplier_id_a", "supplier_id_b"]).size()
counts = counts.reset_index(name="orders")
print(counts.sort_values("orders", ascending=False).head(5).to_string(index=False))

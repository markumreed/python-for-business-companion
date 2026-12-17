"""Name the relationship before joining: count how often each key value appears."""

import pandas as pd

lines = pd.read_csv("data/synthetic/sales.csv")
orders = pd.read_csv("data/synthetic/orders.csv")
shipments = pd.read_csv("data/raw/shipments_raw.csv")


def side(table: pd.DataFrame, key: str | list[str]) -> str:
    """'one' if no key value appears twice in this table, otherwise 'many'."""
    return "many" if table.duplicated(subset=key).any() else "one"


web = lines[lines["store_id"] == "WEB"]
receipts = web.groupby("transaction_id", as_index=False)["quantity"].sum()
pairs = {
    "online receipts : orders": (receipts, "transaction_id", orders, "order_id"),
    "orders : shipments": (orders, "order_id", shipments, "order_id"),
    "online lines : shipments": (web, "transaction_id", shipments, "order_id"),
}
for name, (left, left_key, right, right_key) in pairs.items():
    joined = left.merge(right, left_on=left_key, right_on=right_key)
    relation = f"{side(left, left_key)}-to-{side(right, right_key)}"
    print(f"{name:<25} {relation:<13} {len(left):>5,} and {len(right):>5,} rows"
          f" -> {len(joined):>6,}")
print("Shipments per order:",
      shipments.groupby("order_id").size().value_counts().sort_index().to_dict())

"""Find shipments whose supplier is not in the supplier table, then repair the code."""

import pandas as pd

shipments = pd.read_csv("data/raw/shipments_raw.csv")
suppliers = pd.read_csv("data/synthetic/suppliers.csv")
print(f"Shipments: {len(shipments):,}, shipping cost "
      f"${shipments['shipping_cost'].sum():,.2f}")  # fmt: skip

inner = shipments.merge(suppliers, on="supplier_id", validate="many_to_one")
print(f"Inner join: {len(inner):,} rows, shipping cost "
      f"${inner['shipping_cost'].sum():,.2f}")  # fmt: skip

checked = shipments.merge(suppliers, on="supplier_id", how="left",
                          validate="many_to_one", indicator=True)  # fmt: skip
print(checked["_merge"].value_counts().to_string())
unmatched = checked[checked["_merge"] == "left_only"]
print("Unmatched supplier_id values:", unmatched["supplier_id"].unique().tolist(),
      "| ship dates", unmatched["ship_date"].min(), "to", unmatched["ship_date"].max())

# Wen Zhao: one supplier portal wrote SUP06 as "SUP-6" from October 1 to 20.
shipments["supplier_id"] = shipments["supplier_id"].replace("SUP-6", "SUP06")
checked = shipments.merge(suppliers, on="supplier_id", how="left",
                          validate="many_to_one", indicator=True)  # fmt: skip
print("After the repair:", checked["_merge"].value_counts().to_dict())

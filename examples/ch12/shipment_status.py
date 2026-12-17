"""Which shipments can be judged on time, and are their dates possible?"""

import pandas as pd

from ops_data import load_shipments

shipments = load_shipments()
print(shipments[["order_date", "ship_date", "delivered_date"]].dtypes.to_string())
in_transit = shipments["delivered_date"].isna()
print(f"Shipments {len(shipments)} = delivered {(~in_transit).sum()}"
      f" + in transit {in_transit.sum()}")  # fmt: skip
print("Order status of shipments in transit:",
      shipments.loc[in_transit, "order_status"].value_counts().to_dict())  # fmt: skip
# Is every date possible? The extract covers orders placed through December 10.
after = shipments["ship_date"] > pd.Timestamp("2026-12-10")
print("Ship dates after December 10:", int(after.sum()), "| all in transit:",
      bool(in_transit[after].all()))  # fmt: skip
print("Delivered before shipped:",
      int((shipments["delivered_date"] < shipments["ship_date"]).sum()))  # fmt: skip

# A missing date compares as False with every date, so in transit would look late.
print("NaT <= a promised date:", pd.NaT <= pd.Timestamp("2026-12-12"))
looks_late = shipments["delivered_date"] <= shipments["promised_date"]
print("Counted on time if in transit is kept:", int(looks_late[in_transit].sum()),
      "of", int(in_transit.sum()))  # fmt: skip

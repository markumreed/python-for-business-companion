"""An unusual value is not an error until someone who knows the business says so."""

import pandas as pd

raw = pd.read_csv("data/raw/sales_export_raw.csv")
SHOWN = ["line_id", "transaction_date", "store_id", "product_name", "quantity",
         "unit_price"]  # fmt: skip

print("Lines by quantity:", raw["quantity"].value_counts().sort_index().to_dict())
large = raw[raw["quantity"] >= 50]
print(large[SHOWN].to_string(index=False))
line_net = large["quantity"] * large["unit_price"] - large["discount_amount"]
print("Discount:", large["discount_amount"].sum(), "| net sales:", line_net.sum(),
      "| member ID given:", large["customer_id"].notna().any())  # fmt: skip

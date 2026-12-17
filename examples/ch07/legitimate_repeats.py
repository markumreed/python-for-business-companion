"""Repeated transaction and customer IDs are what the unit of observation predicts.
Removing them as "duplicates" destroys real sales."""

import pandas as pd

raw = pd.read_csv("data/raw/sales_export_raw.csv")


def kept_net_sales(lines: pd.DataFrame) -> float:
    kept = lines[~lines["returned"]]
    return (kept["quantity"] * kept["unit_price"] - kept["discount_amount"]).sum()


print("Lines:", len(raw), "| transactions:", raw["transaction_id"].nunique(),
      "| loyalty members:", raw["customer_id"].nunique())  # fmt: skip
print(f"Net sales in the export (provisional): ${kept_net_sales(raw):,.2f}")

one_per_member = raw.drop_duplicates(subset="customer_id")
print("After drop_duplicates(subset='customer_id'):")
print("  rows left:", len(one_per_member), "| non-member rows left:",
      one_per_member["customer_id"].isna().sum())  # fmt: skip
print(f"  net sales left: ${kept_net_sales(one_per_member):,.2f}")
share = 1 - kept_net_sales(one_per_member) / kept_net_sales(raw)
print(f"  share of net sales removed: {share:.1%}")

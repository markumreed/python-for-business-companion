"""The assistant's scorecard, corrected one step at a time."""

import pandas as pd

from ops_data import delivered_shipments, rate_table

shipments = pd.read_csv("data/clean/shipments_clean.csv")
as_written = shipments["delivered_date"] <= shipments["promised_date"]
written = as_written.groupby(shipments["supplier_id"]).mean()

delivered = delivered_shipments()
overall = rate_table(delivered, "supplier_id")["rate"]
rates = rate_table(delivered, ["supplier_id", "service_level"])["rate"].unstack()
counts = rate_table(delivered, ["supplier_id", "service_level"])["delivered"].unstack()
mix = counts.sum() / counts.sum().sum()
steps = pd.DataFrame({"as written": written, "in transit removed": overall,
                      "company mix": (rates * mix).sum(axis=1)})  # fmt: skip
print((steps * 100).round(1).to_string())
print("SUP03's rank:", steps.rank(ascending=False).loc["SUP03"].astype(int).to_dict())
for column in steps:
    print(f"Bottom three, {column}:", steps[column].nsmallest(3).index.tolist())
print("Average as written:", round(float(as_written.mean()), 4),
      "| delivered only:", round(float(delivered["on_time"].mean()), 4))  # fmt: skip

"""An assistant's supplier scorecard, reproduced to measure it."""

import pandas as pd

# Illustrative AI response (constructed for teaching): the assistant's code, as given.
shipments = pd.read_csv("data/clean/shipments_clean.csv")
shipments["on_time"] = shipments["delivered_date"] <= shipments["promised_date"]
scorecard = shipments.groupby("supplier_id")["on_time"].mean().sort_values()
print(scorecard.round(3).to_string())
print("Average:", round(shipments["on_time"].mean(), 3))
print("Improvement plans:", scorecard.index[:3].tolist())

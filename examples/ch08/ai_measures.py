"""An assistant's category measures, run as written."""

import pandas as pd

df = pd.read_csv("data/clean/sales_export_clean.csv")

# Illustrative AI response (constructed for teaching). The prompt: "Using this sales
# file, give me gross margin and average transaction value by category."
df["revenue"] = df["quantity"] * df["unit_price"] - df["discount_amount"]
df["cost"] = df["quantity"] * df["unit_cost"]
df["margin"] = (df["revenue"] - df["cost"]) / df["revenue"]
summary = df.groupby("category").agg(
    gross_margin=("margin", "mean"),
    avg_transaction_value=("revenue", "mean"),
)
print(summary.round(3).to_string())

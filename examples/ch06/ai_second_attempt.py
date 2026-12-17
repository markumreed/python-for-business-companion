# Illustrative AI response (constructed for teaching). The teammate's second prompt
# supplied the info() output and the data dictionary's column definitions.
import pandas as pd

df = pd.read_csv("data/raw/sales_export_raw.csv")
riverside = df[
    (df["store_id"] == "S02")
    & (df["transaction_date"] >= "2026-03-01")
    & (df["transaction_date"] <= "2026-03-31")
]
transactions = riverside["transaction_id"].count()
revenue = (riverside["quantity"] * riverside["unit_price"]).sum()
print(f"Riverside, March 2026: {transactions} transactions, ${revenue:,.2f} revenue")

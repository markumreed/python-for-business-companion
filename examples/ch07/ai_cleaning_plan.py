# Illustrative AI response (constructed for teaching). The prompt: "Clean
# sales_export_raw.csv for analysis: remove duplicates, handle missing values, fix the
# category labels, and remove outliers." The assistant was shown the column names.
import pandas as pd

df = pd.read_csv("data/raw/sales_export_raw.csv")
df = df.drop_duplicates(subset="customer_id")  # each customer should appear once
df["unit_price"] = df["unit_price"].fillna(0)  # treat missing revenue as zero
df = df[df["quantity"] < 100]  # remove outliers
df["category"] = df["category"].str.strip().str.title()

kept = df[~df["returned"]]
net = (kept["quantity"] * kept["unit_price"] - kept["discount_amount"]).sum()
print(f"Clean rows: {len(df):,} | categories: {df['category'].nunique()}")
print(f"Net sales: ${net:,.2f}")

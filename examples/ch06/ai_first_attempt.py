# Illustrative AI response (constructed for teaching). The prompt: "Using pandas, count
# Riverside's sales in March 2026 and total their revenue. The file is
# sales_export_raw.csv." The assistant had never seen the file.
import pandas as pd

df = pd.read_csv("data/raw/sales_export_raw.csv")
riverside = df[(df["store"] == "Riverside") & (df["month"] == "2026-03")]
transactions = riverside["transaction_id"].count()
revenue = riverside["revenue"].sum()
print(f"Riverside, March 2026: {transactions} transactions, ${revenue:,.2f} revenue")

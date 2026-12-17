"""What cleaning changed: the reconciliation of records, and each figure before and
after. Reads the raw export and the cleaned files that clean_export.py writes (the same
files are in data/clean/)."""

import pandas as pd

raw = pd.read_csv("data/raw/sales_export_raw.csv")
clean = pd.read_csv("data/clean/sales_export_clean.csv")
excluded = pd.read_csv("data/clean/sales_export_excluded.csv")
log = pd.read_csv("data/clean/sales_cleaning_log.csv").set_index("decision")


def with_net(lines: pd.DataFrame) -> pd.DataFrame:
    kept = lines[~lines["returned"]]
    net = kept["quantity"] * kept["unit_price"] - kept["discount_amount"]
    return kept.assign(net_sales=net)


print("Records")
print("  raw rows:", len(raw), "| retained:", len(clean), "| excluded:", len(excluded))
for reason, count in excluded["reason"].value_counts().items():
    print(f"  excluded, {reason}: {count}")
labels = log.loc["Standardize category labels", "records_affected"]
print("  corrected: prices", clean["price_recovered"].sum(), "| labels", labels)
print("  flagged: bulk", clean["flag_bulk_order"].sum(), "| no cost",
      clean["flag_cost_missing"].sum())  # fmt: skip
print("  transactions: raw", raw["transaction_id"].nunique(), "| clean",
      clean["transaction_id"].nunique())  # fmt: skip

before = with_net(raw)
after = with_net(clean)
print(f"Net sales: provisional ${before['net_sales'].sum():,.2f}"
      f" | clean ${after['net_sales'].sum():,.2f}")  # fmt: skip

table = pd.DataFrame({
    "provisional": before.groupby("category")["net_sales"].sum(),
    "clean": after.groupby("category")["net_sales"].sum(),
})
table = table.dropna()  # keep the five dictionary labels, which exist in both
table["change"] = table["clean"] - table["provisional"]
print(table.round(2).sort_values("clean", ascending=False).to_string())
elsewhere = before.loc[~before["category"].isin(table.index), "net_sales"].sum()
print(f"Provisional net sales under the other {before['category'].nunique() - 5}"
      f" labels: ${elsewhere:,.2f}")  # fmt: skip

stores = pd.DataFrame({
    "provisional": before.groupby("store_id")["net_sales"].sum(),
    "clean": after.groupby("store_id")["net_sales"].sum(),
})
stores["change"] = (stores["clean"] - stores["provisional"]).round(2)
print(stores[stores["change"] != 0].round(2).to_string())

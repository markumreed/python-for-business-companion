"""Clean the raw sales export. The raw file is read and never changed; each decision is
logged with its reason, the records it affected, and a check that it did what it says.

Writes output/sales_export_clean.csv, output/sales_export_excluded.csv (every removed
row, with its reason), and output/sales_cleaning_log.csv."""

import os

import pandas as pd

CATEGORIES = ["Kitchen", "Bedding & Bath", "Small Appliances", "Home Decor", "Storage"]

raw = pd.read_csv("data/raw/sales_export_raw.csv")
sales = raw.copy()  # work on a copy; the raw file stays as delivered
log = []
excluded = []


def record(decision, reason, affected, before, after, verification):
    log.append({"decision": decision, "reason": reason, "records_affected": affected,
                "rows_before": before, "rows_after": after,
                "verification": verification})  # fmt: skip


# 1. Exact duplicate rows: one line uploaded twice is one sale (the S03 upload retry).
before = len(sales)
is_copy = sales.duplicated()
excluded.append(sales[is_copy].assign(reason="exact duplicate of an earlier row"))
sales = sales[~is_copy]
record("Remove exact duplicate rows",
       "Upload retry repeated lines; each line_id is one sale",
       int(is_copy.sum()), before, len(sales),
       f"line_id unique afterward: {sales['line_id'].is_unique}")  # fmt: skip

# 2. Voided register lines carry quantity 0; they are not sales.
before = len(sales)
is_void = sales["quantity"] == 0
excluded.append(sales[is_void].assign(reason="voided register line (quantity 0)"))
sales = sales[~is_void]
record("Exclude voided lines", "POS records a voided line with quantity 0",
       int(is_void.sum()), before, len(sales),
       f"lowest quantity afterward: {sales['quantity'].min()}")  # fmt: skip

# 3. Category labels: strip spaces, one capitalization, and the 2025 name mapped.
old_labels = sales["category"]
sales["category"] = (
    sales["category"].str.strip().str.title().replace({"Bed & Bath": "Bedding & Bath"})
)
changed = int((old_labels != sales["category"]).sum())
record("Standardize category labels",
       "Case and spacing variants; 'Bed & Bath' renamed 'Bedding & Bath' in 2026",
       changed, len(sales), len(sales),
       f"labels afterward: {sales['category'].nunique()}, all in the dictionary: "
       f"{sales['category'].isin(CATEGORIES).all()}")  # fmt: skip

# 4. Missing unit prices: list prices did not change in 2026, and every product has
#    one price on its other lines, so that price is used and the line is flagged.
missing = sales["unit_price"].isna()
list_price = sales.groupby("product_id")["unit_price"].max()
sales["price_recovered"] = missing
sales.loc[missing, "unit_price"] = sales.loc[missing, "product_id"].map(list_price)
record("Recover missing unit prices",
       "Price service outage; list price applies (no 2026 price changes)",
       int(missing.sum()), len(sales), len(sales),
       f"missing prices afterward: {sales['unit_price'].isna().sum()}")  # fmt: skip

# 5. Flags for lines that are kept but need care in analysis.
sales["flag_bulk_order"] = sales["quantity"] >= 50
sales["flag_cost_missing"] = sales["unit_cost"].isna()
record("Flag bulk lines (quantity 50 or more)",
       "Confirmed corporate order: legitimate but unusual; keep",
       int(sales["flag_bulk_order"].sum()), len(sales), len(sales),
       "kept and flagged")  # fmt: skip
record("Flag lines with no unit cost",
       "New product P058 has no standard cost; exclude from profit measures only",
       int(sales["flag_cost_missing"].sum()), len(sales), len(sales),
       "kept and flagged")  # fmt: skip

os.makedirs("output", exist_ok=True)
sales.to_csv("output/sales_export_clean.csv", index=False)
pd.concat(excluded).to_csv("output/sales_export_excluded.csv", index=False)
cleaning_log = pd.DataFrame(log)
cleaning_log.to_csv("output/sales_cleaning_log.csv", index=False)

shown = cleaning_log[["decision", "records_affected", "rows_after"]]
print(shown.to_string(index=False))
removed = sum(len(rows) for rows in excluded)
print(f"Raw rows {len(raw)} = clean {len(sales)} + excluded {removed}:",
      len(raw) == len(sales) + removed)  # fmt: skip

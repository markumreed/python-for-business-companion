"""Enrich the sales lines with product attributes, and watch the rows and the money."""

import pandas as pd

lines = pd.read_csv("data/synthetic/sales.csv")
products = pd.read_csv("data/raw/products_raw.csv")

# Net sales per line, as in Chapter 8: a returned line stays, with no net sales.
after_discount = lines["quantity"] * lines["unit_price"] - lines["discount_amount"]
lines["net_sales"] = after_discount.where(~lines["returned"], 0.0)
print(f"Before: {len(lines):,} lines, net sales ${lines['net_sales'].sum():,.2f}")

enriched = lines.merge(products, on="product_id", how="left")
print(f"After:  {len(enriched):,} rows, net sales ${enriched['net_sales'].sum():,.2f}")

repeated = enriched[enriched["line_id"].duplicated(keep=False)]
print("Lines that now appear twice:", repeated["line_id"].nunique(),
      "| products:", repeated["product_id"].unique().tolist())  # fmt: skip
print(products.loc[products["product_id"] == "P017",
                   ["product_id", "unit_cost", "supplier_id"]].to_string())  # fmt: skip

try:
    lines.merge(products, on="product_id", how="left", validate="many_to_one")
except pd.errors.MergeError as error:
    print("MergeError:", str(error).splitlines()[0])

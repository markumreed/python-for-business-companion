"""Rebuild the reporting team's flat export from the separate tables, and compare."""

import pandas as pd

lines = pd.read_csv("data/synthetic/sales.csv")
products = pd.read_csv("data/raw/products_raw.csv")
stores = pd.read_csv("data/synthetic/stores.csv")
export = pd.read_csv("data/synthetic/sales_export.csv")

# Wen Zhao: SUP06 replaced SUP02 for P017; the SUP02 row should have been retired.
stale = (products["product_id"] == "P017") & (products["supplier_id"] == "SUP02")
products = products[~stale]
print("Product key unique now:", products["product_id"].is_unique)

stores["channel"] = "Store"
stores.loc[stores["store_id"] == "WEB", "channel"] = "Online"
stores = stores.rename(columns={"region": "store_region"})

rebuilt = (
    lines.merge(products, on="product_id", how="left", validate="many_to_one")
    .merge(stores, on="store_id", how="left", validate="many_to_one")
)
print("Rows:", len(lines), "->", len(rebuilt))
print("Lines with no product:", int(rebuilt["category"].isna().sum()),
      "| with no store:", int(rebuilt["store_region"].isna().sum()))  # fmt: skip

rebuilt = rebuilt[export.columns]  # the export's columns, in the export's order
print("Identical to the reporting team's export:", rebuilt.equals(export))

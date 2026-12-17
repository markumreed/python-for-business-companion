"""Repair the assistant's summary one error at a time and measure each repair."""

import pandas as pd

sales = pd.read_csv("data/synthetic/sales.csv")
raw_products = pd.read_csv("data/raw/products_raw.csv")
raw_shipments = pd.read_csv("data/raw/shipments_raw.csv")
products = pd.read_csv("data/clean/products_clean.csv")
shipments = pd.read_csv("data/clean/shipments_clean.csv")
suppliers = pd.read_csv("data/synthetic/suppliers.csv")
online = sales[sales["store_id"] == "WEB"].copy()
after_discount = online["quantity"] * online["unit_price"] - online["discount_amount"]
online["net_sales"] = after_discount.where(~online["returned"], 0.0)


def summary(product_table, shipment_table, keys, how):
    """Rows, shipments counted, shipping cost, and net sales after the three joins."""
    df = online.merge(product_table[["product_id", "supplier_id"]], on="product_id")
    df = df.merge(shipment_table, left_on=["transaction_id", *keys[1:]],
                  right_on=["order_id", *keys[1:]], suffixes=("_product", ""))
    df = df.merge(suppliers, on="supplier_id", how=how)
    return [len(df), df["shipment_id"].count(),
            round(df["shipping_cost"].sum(), 2), round(df["net_sales"].sum(), 2)]


steps = {
    "as written": summary(raw_products, raw_shipments, ["order_id"], "inner"),
    "1 retire P017's old row": summary(products, raw_shipments, ["order_id"], "inner"),
    "2 match on order and supplier": summary(products, raw_shipments,
                                             ["order_id", "supplier_id"], "inner"),
    "3 repair SUP-6": summary(products, shipments,
                              ["order_id", "supplier_id"], "inner"),
}
columns = ["rows", "shipment_ids", "shipping_cost", "net_sales"]
table = pd.DataFrame(steps, index=columns, dtype=object).T
print(table.to_string())
cost = shipments["shipping_cost"].sum()
print(f"4 count and sum shipments in their own table: {len(shipments):,} shipments, "
      f"${cost:,.2f}")  # fmt: skip

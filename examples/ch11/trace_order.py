"""Follow one online order through the tables, small enough to check by hand."""

import pandas as pd

ORDER = "W003882"
lines = pd.read_csv("data/synthetic/sales.csv")
products = pd.read_csv("data/clean/products_clean.csv")
shipments = pd.read_csv("data/clean/shipments_clean.csv")

mine = lines[lines["transaction_id"] == ORDER].merge(
    products[["product_id", "product_name", "supplier_id"]], on="product_id"
)
mine["net_sales"] = mine["quantity"] * mine["unit_price"] - mine["discount_amount"]
mine["net_sales"] = mine["net_sales"].where(~mine["returned"], 0.0)
print(mine[["line_id", "product_id", "product_name", "supplier_id", "net_sales"]]
      .to_string(index=False))  # fmt: skip
legs = shipments[shipments["order_id"] == ORDER]
print(legs[["shipment_id", "supplier_id", "shipping_cost",
            "supplier_id_corrected"]].to_string(index=False))  # fmt: skip

wrong = mine.merge(legs, left_on="transaction_id", right_on="order_id")
right = mine.merge(legs, left_on=["transaction_id", "supplier_id"],
                   right_on=["order_id", "supplier_id"], validate="one_to_one")
for name, table in [("order_id only", wrong), ("order and supplier", right)]:
    print(f"{name}: {len(table)} rows, net sales ${table['net_sales'].sum():.2f}, "
          f"shipping ${table['shipping_cost'].sum():.2f}")  # fmt: skip

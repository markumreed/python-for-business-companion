"""Profile the key of every table before joining any of them."""

import pandas as pd

from join_checks import key_report

tables = {
    "sales lines": ("data/synthetic/sales.csv", "line_id"),
    "products": ("data/raw/products_raw.csv", "product_id"),
    "stores": ("data/synthetic/stores.csv", "store_id"),
    "customers": ("data/raw/customers_raw.csv", "customer_id"),
    "orders": ("data/synthetic/orders.csv", "order_id"),
    "shipments": ("data/raw/shipments_raw.csv", "shipment_id"),
    "suppliers": ("data/synthetic/suppliers.csv", "supplier_id"),
}
report = {}
for name, (path, key) in tables.items():
    report[name] = {"key": key, **key_report(pd.read_csv(path), key)}
print(pd.DataFrame(report).T.to_string())

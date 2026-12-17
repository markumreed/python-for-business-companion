"""Four joins of two tiny tables, small enough to check by hand."""

import pandas as pd

lines = pd.read_csv("data/small/join_sales.csv")
products = pd.read_csv("data/small/join_products.csv")
print(f"Before: {len(lines)} lines, net sales ${lines['net_sales'].sum():.2f}")

for how in ["inner", "left", "right", "outer"]:
    joined = lines.merge(products, on="product_id", how=how)
    print(f"\n{how}: {len(joined)} rows, net sales ${joined['net_sales'].sum():.2f}")
    print(joined.to_string(index=False))

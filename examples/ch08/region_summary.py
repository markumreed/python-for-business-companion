"""A regional total can be one store's story."""

from sales_lines import sales_lines

lines = sales_lines()
regions = lines.groupby("store_region").agg(
    stores=("store_id", "nunique"),
    net_sales=("net_sales", "sum"),
    gross_profit=("gross_profit", "sum"),
    costed_net_sales=("costed_net_sales", "sum"),
)
regions["margin"] = regions["gross_profit"] / regions["costed_net_sales"]
print(regions[["stores", "net_sales", "gross_profit", "margin"]].round(3).to_string())

north = lines[lines["store_region"] == "North"]
by_store = north.groupby("store_id")[["gross_profit", "costed_net_sales"]].sum()
print()
print("North by store:")
print((by_store["gross_profit"] / by_store["costed_net_sales"]).round(3).to_string())

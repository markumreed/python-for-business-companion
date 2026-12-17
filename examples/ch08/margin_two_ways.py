"""The company's margin is a ratio of sums, not an average of product margins."""

from sales_lines import sales_lines

lines = sales_lines()
products = lines.groupby(["category", "product_name"])[
    ["gross_profit", "costed_net_sales"]].sum()  # fmt: skip
products = products[products["costed_net_sales"] > 0]  # P058 has no cost: left out
products["margin"] = products["gross_profit"] / products["costed_net_sales"]

company = products["gross_profit"].sum() / products["costed_net_sales"].sum()
unweighted = products["margin"].mean()  # every product counts equally
weights = products["costed_net_sales"] / products["costed_net_sales"].sum()
weighted = (products["margin"] * weights).sum()  # each product by its net sales

print(f"Products with a known cost: {len(products)}")
print(f"Company gross margin (ratio of sums):         {company:.2%}")
print(f"Average of product margins (unweighted):      {unweighted:.2%}")
print(f"Average of product margins (weighted by net): {weighted:.2%}")
print()
print("Lowest and highest product margins:")
ranked = products["margin"].sort_values()
print(ranked.head(3).round(3).to_string())
print(ranked.tail(3).round(3).to_string())

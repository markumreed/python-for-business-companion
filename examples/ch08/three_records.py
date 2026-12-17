"""Three lines to check by hand: one discounted, one returned, one with no cost."""

import pandas as pd

from sales_lines import sales_lines

pd.set_option("display.width", 88)
lines = sales_lines().set_index("line_id")
chosen = lines.loc[["L0027492", "L0030189", "L0032341"]]
inputs = ["quantity", "unit_price", "discount_amount", "unit_cost", "returned"]
results = ["net_sales", "cogs", "gross_profit"]
print(chosen[inputs].to_string())
print()
print(chosen[results].to_string())

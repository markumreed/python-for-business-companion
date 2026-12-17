"""A month with no row is not a month with zero sales."""

import pandas as pd

from sales_lines import sales_lines

lines = sales_lines()
lines["month"] = lines["transaction_date"].str[:7]  # "2026-08"
west = lines[lines["store_region"] == "West"]
monthly = pd.pivot_table(west, values="net_sales", index="month",
                         columns="store_id", aggfunc="sum")  # fmt: skip
print(monthly.round(0).to_string())
print()
print("Average month, blanks left out:", monthly.mean().round(0).to_dict())
print("Average month, blanks as zero: ",
      monthly.fillna(0).mean().round(0).to_dict())  # fmt: skip
print("Months counted:", monthly.count().to_dict())

"""Exercise 7: predict each printed line before running this program."""

import pandas as pd

sample = pd.read_csv("data/small/sales_sample.csv")
by_price = sample.sort_values(["unit_price", "line_id"], ascending=[False, True])

print(by_price.iloc[0]["product_name"])
print(by_price.loc[0, "product_name"])
print(by_price.index[:3].tolist())

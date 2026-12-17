"""Changing values in some rows: two selections in a row change nothing; one loc
assignment changes the DataFrame itself."""

import pandas as pd

sample = pd.read_csv("data/small/sales_sample.csv")
print("Discounts before:", sample["discount_amount"].sum())

sample[sample["quantity"] > 1]["discount_amount"] = 0.0  # chained: two steps
print("After the chained assignment:", sample["discount_amount"].sum())

sample.loc[sample["quantity"] > 1, "discount_amount"] = 0.0  # one step, with loc
print("After the loc assignment:", sample["discount_amount"].sum())

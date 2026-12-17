"""Read a CSV file into a DataFrame and look at it before using it: the small
Riverside sample (14 lines, March 1-3, 2026), small enough to check by hand."""

import pandas as pd

sample = pd.read_csv("data/small/sales_sample.csv")
print("Shape:", sample.shape)
print(sample.dtypes)  # every column name, with the type pandas chose for it
print(sample[["line_id", "transaction_id", "product_name", "quantity"]].head())
print(sample[["line_id", "transaction_id", "product_name", "quantity"]].tail(2))
print("Lines:", len(sample), "| transactions:", sample["transaction_id"].nunique())

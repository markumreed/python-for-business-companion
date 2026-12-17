"""Four common mistakes with masks, column names, and labels, each caught so that its
message can be read (Chapter 4: try and except)."""

import pandas as pd

sample = pd.read_csv("data/small/sales_sample.csv")

try:  # & is applied before ==, so this compares "S02" & sample["returned"] first
    sample[sample["store_id"] == "S02" & sample["returned"]]
except TypeError as error:
    print("1. Missing parentheses: TypeError")
    print("  ", error)

try:  # and needs one True or False, not a column of them
    sample[(sample["store_id"] == "S02") and (sample["returned"])]
except ValueError as error:
    print("2. and instead of &: ValueError")
    print("  ", error)

try:  # column names are case-sensitive
    sample["Store_ID"]
except KeyError as error:
    print("3. Misspelled column: KeyError", error)

# 4. No error at all: loc takes labels, and these rows are labeled 3, 9, and 10.
bedding = sample[sample["category"] == "Bedding & Bath"]
print("4. Labels:", bedding.index.tolist(), "| loc[0:2] rows:", len(bedding.loc[0:2]),
      "| iloc[0:2] rows:", len(bedding.iloc[0:2]))  # fmt: skip

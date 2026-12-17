"""Four cleaning mistakes. None raises an error; each prints what it did."""

import pandas as pd

raw = pd.read_csv("data/raw/sales_export_raw.csv")

# 1. dropna() removes every row with any blank, and most blanks here are not errors.
print("1. dropna(): rows left", len(raw.dropna()), "of", len(raw))

# 2. keep=False marks every copy as a duplicate, so the original lines go too.
removed = len(raw) - len(raw.drop_duplicates(keep=False))
print("2. drop_duplicates(keep=False): rows removed", removed, "instead of",
      raw.duplicated().sum())  # fmt: skip

# 3. title() changes capitals but not spaces.
print("3. Labels after title() alone:", raw["category"].str.title().nunique(),
      "| after strip() and title():",
      raw["category"].str.strip().str.title().nunique())  # fmt: skip

# 4. NaN is not equal to anything, not even NaN, so == finds no blanks.
print("4. == float('nan') finds", (raw["unit_price"] == float("nan")).sum(),
      "blanks | isna() finds", raw["unit_price"].isna().sum())  # fmt: skip

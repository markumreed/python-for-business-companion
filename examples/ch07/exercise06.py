"""Exercise 6: predict each printed line before running this program."""

import pandas as pd

labels = pd.Series([" Kitchen", "kitchen", "Kitchen ", "Bed & Bath", "STORAGE",
                    "Storage"])  # fmt: skip
print(labels.nunique())
print(labels.str.strip().nunique())
print(labels.str.strip().str.title().nunique())
standard = labels.str.strip().str.title().replace({"Bed & Bath": "Bedding & Bath"})
print(standard.value_counts().to_dict())

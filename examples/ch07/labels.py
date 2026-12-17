"""Category labels: 26 spellings of five categories. repr() shows the stray spaces."""

import pandas as pd

raw = pd.read_csv("data/raw/sales_export_raw.csv")

counts = raw["category"].value_counts()
counts.index = counts.index.map(repr)  # 'Kitchen ' shows its trailing space
print("Labels in use:", len(counts))
print(counts.to_string())

standard = raw["category"].str.strip().str.title()
print("After strip() and title():", standard.nunique(), "labels")
print(sorted(standard.unique()))
standard = standard.replace({"Bed & Bath": "Bedding & Bath"})
print("After mapping the old name:", standard.nunique(), "labels")
print("Lines whose label changed:", (standard != raw["category"]).sum())

old_name = raw[raw["category"] == "Bed & Bath"]
print("'Bed & Bath' by store:", old_name["store_id"].value_counts().to_dict(),
      "| dates:", old_name["transaction_date"].min(), "to",
      old_name["transaction_date"].max())  # fmt: skip

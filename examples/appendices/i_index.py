"""Appendix I (optional): explicit index management with loc and iloc."""

import pandas as pd

stores = pd.read_csv("data/synthetic/stores.csv")
print(stores.columns.tolist()[:4])

# set_index makes a column the row labels; loc then finds rows by label
by_id = stores.set_index("store_id")
print(by_id.loc["S05", "store_name"])
print(by_id.loc["S02":"S04", "store_name"].tolist())  # a label slice includes S04

# loc with a condition and a list of columns; iloc by position (end excluded)
standard = by_id.loc[by_id["store_type"] == "Standard", ["store_name", "region"]]
print(standard.iloc[:2].to_string())

# Labels survive filtering and sorting; reset_index turns them back into a column
ranked = standard.sort_values("store_name").reset_index()
print(ranked.index.tolist(), ranked["store_id"].tolist())

# sort_index puts rows in label order. Labels need not be unique, so check when they
# should be: a repeated store_id would make loc return two rows instead of one
print(by_id.sort_index(ascending=False).index[:3].tolist())
doubled = pd.concat([stores, stores.head(1)]).set_index("store_id")
print("Unique labels:", by_id.index.is_unique, "|", doubled.index.is_unique)
print(doubled.loc["S01", "store_name"].tolist())

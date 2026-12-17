"""First contact with the year's sales export, as HarborPoint's systems delivered it.
Inspect before analyzing: what one row is, which columns exist and their types, how
many values are missing, and the range of each number."""

import pandas as pd

print("pandas", pd.__version__)  # Colab may have a different version
export = pd.read_csv("data/raw/sales_export_raw.csv")
print("Shape:", export.shape)
print("--- The first row, read down ---")
print(export.iloc[0])
print("--- info() ---")
export.info()
print("--- describe() ---")
print(export.describe().round(2))

"""Write Riverside's kept March lines to a CSV file, read the file back, and check it.
Writing the index adds a column that the original did not have."""

import os

import pandas as pd

export = pd.read_csv("data/raw/sales_export_raw.csv")
in_march = (export["transaction_date"] >= "2026-03-01") & (
    export["transaction_date"] <= "2026-03-31"
)
march = export[(export["store_id"] == "S02") & in_march]
kept = march[~march["returned"]]

os.makedirs("output", exist_ok=True)  # create the folder if it does not exist
kept.to_csv("output/riverside_march_kept.csv", index=False)
back = pd.read_csv("output/riverside_march_kept.csv")
print("Written:", kept.shape, "| read back:", back.shape)
print("Same line IDs, in order:", back["line_id"].tolist() == kept["line_id"].tolist())

kept.to_csv("output/with_index.csv")  # index=True is the default
print("With the index:", pd.read_csv("output/with_index.csv").columns[:2].tolist())

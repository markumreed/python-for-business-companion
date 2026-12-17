"""Blank daily totals: a closed store and a failed upload look the same in the file.
The store calendar, kept by the data team, says which blank is which."""

import numpy as np
import pandas as pd

daily = pd.read_csv("data/small/store_daily_revenue.csv")
calendar = pd.read_csv("data/small/store_calendar.csv")

# The two files must list the same store-days in the same order before combining.
aligned = daily["date"].equals(calendar["date"]) and daily["store_id"].equals(
    calendar["store_id"]
)
print("Same store-days in the same order:", aligned)
daily["status"] = calendar["status"]
daily["note"] = calendar["note"]
print(daily[daily["net_sales"].isna()].to_string(index=False))

# A closed store sold nothing: a true zero. A failed upload is unknown: it stays blank.
daily["closed"] = daily["status"].str.startswith("closed")
daily["known_sales"] = np.where(daily["closed"], 0.0, daily["net_sales"])
daily["unknown"] = daily["known_sales"].isna()
summary = daily.groupby("store_id").agg(
    days=("date", "size"),
    closed=("closed", "sum"),
    unknown=("unknown", "sum"),
    reported=("net_sales", "count"),
    known_total=("known_sales", "sum"),
)
summary["per_reported_day"] = (summary["known_total"] / summary["reported"]).round(2)
print(summary.to_string())

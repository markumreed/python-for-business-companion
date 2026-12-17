"""Daily sales summarized by week, month, and quarter with resample."""

import pandas as pd

from finance_data import sales_lines

lines = sales_lines()
daily = lines.groupby("transaction_date")["net_sales"].sum()
calendar = pd.date_range(daily.index.min(), daily.index.max(), freq="D")
print(f"Days with sales: {len(daily)} of {len(calendar)} calendar days,"
      f" {daily.index.min():%b %d} to {daily.index.max():%b %d, %Y}")  # fmt: skip

# resample groups a date-indexed series into periods; the label is the period's end.
weekly = daily.resample("W-SUN").agg(["sum", "count"])
weekly.columns = ["net_sales", "days"]
print("Weeks ending on Sunday:", len(weekly))
print(weekly.iloc[[0, 1, -2, -1]].round(2).to_string())

monthly = daily.resample("ME").agg(["sum", "count"])
monthly.columns = ["net_sales", "days"]
print(monthly.tail(3).round(2).to_string())

calendar_quarters = daily.resample("QE").sum()
fiscal_quarters = daily.resample("QE-JAN").sum()
print("Quarters ending Mar, Jun, Sep, Dec:", calendar_quarters.round(0).tolist())
print("Quarters ending Jan, Apr, Jul, Oct:", fiscal_quarters.round(0).tolist())

"""Components of a date with .dt, and a fair comparison of weekdays."""

import pandas as pd

from finance_data import sales_lines

lines = sales_lines()
date = lines["transaction_date"]
print(pd.DataFrame({"date": date, "year": date.dt.year, "month": date.dt.month,
                    "day": date.dt.day, "weekday": date.dt.day_name(),
                    "week": date.dt.isocalendar().week}).iloc[[0, -1]]
      .to_string(index=False))  # fmt: skip

# Total by weekday, then per day: the year does not hold the same number of each.
daily = lines.groupby("transaction_date")["net_sales"].sum().to_frame()
daily["weekday"] = daily.index.day_name()
order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
         "Sunday"]  # fmt: skip
table = daily.groupby("weekday")["net_sales"].agg(["sum", "count"]).loc[order]
table.columns = ["net_sales", "days"]
table["per_day"] = table["net_sales"] / table["days"]
print(table.round(0).astype(int).to_string())

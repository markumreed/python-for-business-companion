"""The assistant compared the latest week with the one before. How many days, and which
days, does each week hold? Compare the same weekdays in both weeks."""

from evidence import sales_lines, weekly

weeks = weekly()
short = weeks.index[weeks["days"] < 7]
print("Weeks with fewer than 7 days:", short.strftime("%Y-%m-%d").tolist())

before, latest = weeks.iloc[-2], weeks.iloc[-1]
total = (latest["web_sales"] / before["web_sales"] - 1) * 100
per_day = (latest["web_sales"] / latest["days"]) / (before["web_sales"] / 7) - 1
print(f"Web sales, week totals: {before['web_sales']:.1f} -> {latest['web_sales']:.1f}"
      f" ({total:+.1f}%); per day: {per_day * 100:+.1f}%")  # fmt: skip

# The latest week holds Monday to Thursday. Compare it with Monday to Thursday before.
lines = sales_lines()
web = lines[lines["business_unit"] == "E-commerce"]
daily = web.groupby("transaction_date")["net_sales"].sum()
latest_days = daily.loc["2026-12-07":"2026-12-10"]
same_days = daily.loc["2026-11-30":"2026-12-03"]
print("Latest days:  ", latest_days.index.strftime("%a %b %d").tolist())
print("Same weekdays:", same_days.index.strftime("%a %b %d").tolist())
change = (latest_days.sum() / same_days.sum() - 1) * 100
print(f"Monday to Thursday: {same_days.sum():.1f} -> {latest_days.sum():.1f}"
      f" ({change:+.1f}%)")  # fmt: skip

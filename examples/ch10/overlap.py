"""The platforms' attributed conversions against the online orders actually placed."""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

weeks = pd.read_csv("data/clean/campaigns_clean.csv", parse_dates=["week_start"])
orders = pd.read_csv("data/synthetic/orders.csv", parse_dates=["order_date"])

# Each order belongs to the week (Monday to Sunday) in which it was placed.
days_since_monday = pd.to_timedelta(orders["order_date"].dt.day_of_week, unit="D")
orders["week_start"] = orders["order_date"] - days_since_monday

weekly = weeks.groupby("week_start")[["conversions"]].sum()
weekly["orders_placed"] = orders.groupby("week_start").size()  # cancelled included
print(weekly.sum().to_string())
print("Weeks with more conversions than orders:",
      (weekly["conversions"] > weekly["orders_placed"]).sum(), "of", len(weekly))
november = weekly[weekly.index.month == 11]
print("November weeks:", november.sum().to_dict())

fig, ax = plt.subplots(figsize=(7.5, 3.6), layout="constrained")
ax.plot(weekly.index, weekly["conversions"], color="#f47230", linewidth=2)
ax.plot(weekly.index, weekly["orders_placed"], color="#257de0", linewidth=2)
line = {"arrowprops": {"arrowstyle": "-", "color": "0.4"}, "ha": "right"}
ax.annotate("Conversions the platforms credited", xy=(pd.Timestamp("2026-11-02"), 242),
            xytext=(pd.Timestamp("2026-10-12"), 215), **line)
ax.annotate("Online orders placed", xy=(pd.Timestamp("2026-03-23"), 80),
            xytext=(pd.Timestamp("2026-05-04"), 40), **line)
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
ax.set_title("The platforms credited more conversions than there were orders",
             loc="left")
ax.set_xlabel("Week starting (2026)")
ax.set_ylabel("Per week")
ax.set_ylim(bottom=0)
ax.spines[["top", "right"]].set_visible(False)
fig.savefig("figures/conversions_vs_orders.png", dpi=150)

drawn = [list(line.get_ydata()) for line in ax.lines]
print("Lines equal the table:", drawn == [list(weekly["conversions"]),
                                         list(weekly["orders_placed"])])

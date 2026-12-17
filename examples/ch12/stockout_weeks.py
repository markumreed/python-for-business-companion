"""Weekly stockout rate by distribution center, with missing weeks as gaps."""

import matplotlib.pyplot as plt
import pandas as pd

inventory = pd.read_csv("data/raw/inventory_raw.csv", parse_dates=["snapshot_date"])
inventory["stockout"] = inventory["on_hand_units"] == 0
weekly = inventory.pivot_table(index="snapshot_date", columns="location_id",
                               values="stockout", aggfunc="mean")  # fmt: skip
# Every Monday of the year, so a week with no snapshot shows as a gap, not a zero.
mondays = pd.date_range("2026-01-05", "2026-12-07", freq="7D")
weekly = weekly.reindex(mondays) * 100
gaps = weekly.index[weekly["DC-WEST"].isna()]
print("Mondays:", len(weekly), "| without a DC-WEST snapshot:",
      [d.date().isoformat() for d in gaps])  # fmt: skip

fig, ax = plt.subplots(figsize=(9, 4))
for dc, style in [("DC-EAST", "-"), ("DC-WEST", "--")]:
    ax.plot(weekly.index, weekly[dc], style, label=dc)  # a NaN leaves a gap
ax.annotate("no DC-WEST snapshots\nSep 14 and 21",
            xy=(pd.Timestamp("2026-09-17"), 11),
            xytext=(pd.Timestamp("2026-07-20"), 15.5), fontsize=9,
            arrowprops={"arrowstyle": "->"})  # fmt: skip
ax.set_ylabel("Products out of stock (%)")
ax.set_xlabel("Snapshot (Monday)")
ax.set_title("DC-WEST runs out more often, most of all in November and December")
ax.legend()
fig.tight_layout()
fig.savefig("figures/stockout_weeks.png", dpi=150)

inventory["month"] = inventory["snapshot_date"].dt.month
monthly = inventory.groupby(["month", "location_id"])["stockout"].agg(
    snapshots="size", percent="mean").unstack()  # fmt: skip
monthly["percent"] = monthly["percent"] * 100
print(monthly.loc[8:12].round(1).to_string())

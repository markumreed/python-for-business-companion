"""Monthly conversion rates, each a ratio of sums, as a point plot."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from campaign_measures import summarize

weeks = pd.read_csv("data/clean/campaigns_clean.csv")
weeks["month"] = weeks["week_start"].str[:7]  # a week belongs to the month it starts in
always_on = weeks[weeks["campaign_id"].isin(["CMP01", "CMP05", "CMP08"])]
monthly = summarize(always_on, ["campaign_id", "channel", "month"]).reset_index()
monthly["campaign"] = monthly["campaign_id"] + " " + monthly["channel"]
monthly["percent"] = monthly["conversion_rate"] * 100  # a ratio of sums per month
print("Rows per point:", monthly.groupby(["campaign", "month"]).size().max())

fig, ax = plt.subplots(figsize=(8, 3.6), layout="constrained")
sns.pointplot(data=monthly, x="month", y="percent", hue="campaign",
              errorbar=None, palette=["#257de0", "#f47230", "#00b894"],
              markersize=5, ax=ax)  # one row per point: nothing is averaged
ax.set_title("Monthly conversion rate, three always-on campaigns, 2026", loc="left")
ax.set_xlabel("Month in which the week starts")
ax.set_ylabel("Conversions per 100 clicks")
ax.set_ylim(0, 3)
ax.tick_params(axis="x", labelrotation=45)
ax.legend(title="", frameon=False, ncols=3)
ax.spines[["top", "right"]].set_visible(False)
fig.savefig("figures/monthly_conversion_rate.png", dpi=150)

table = monthly.pivot(index="month", columns="campaign", values="percent")
print(table.round(2).to_string())
series = [line for line in ax.lines if len(line.get_ydata()) == len(table)]
drawn = [[round(float(y), 6) for y in line.get_ydata()] for line in series]
print("Points equal the table:",
      drawn == [list(table[c].round(6)) for c in table.columns])  # legend lines skipped

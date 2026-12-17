"""More conversions, lower conversion rate: totals and rates side by side."""

import matplotlib.pyplot as plt
import pandas as pd

from campaign_measures import summarize

weeks = pd.read_csv("data/clean/campaigns_clean.csv")
table = summarize(weeks, "campaign_id")
table["per_week"] = table["conversions"] / table["weeks"]

pair = table.loc[["CMP08", "CMP02"], ["weeks", "clicks", "conversions", "per_week",
                                       "conversion_rate"]]  # fmt: skip
print(pair.round(4).to_string())

order = table.sort_values("conversions").index
fig, (left, right) = plt.subplots(1, 2, figsize=(8, 3.6), sharey=True,
                                  layout="constrained")  # fmt: skip
left.barh(order, table.loc[order, "conversions"], color="#257de0")
left.set_title("Conversions (total)", loc="left")
left.set_xlabel("Conversions, weeks starting Jan 5 to Nov 30, 2026")
right.barh(order, table.loc[order, "conversion_rate"] * 100, color="#f47230")
right.set_title("Conversion rate (conversions ÷ clicks)", loc="left")
right.set_xlabel("Percent of clicks")
for ax in (left, right):
    ax.spines[["top", "right"]].set_visible(False)
fig.savefig("figures/conversions_and_rate.png", dpi=150)

drawn = [round(bar.get_width(), 4) for bar in left.patches]
print("Left bars equal the table:", drawn == list(table.loc[order, "conversions"]))
drawn = [round(bar.get_width(), 4) for bar in right.patches]
print("Right bars equal the table:",
      drawn == list((table.loc[order, "conversion_rate"] * 100).round(4)))

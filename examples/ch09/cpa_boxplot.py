"""Weekly cost per acquisition by campaign as box plots, read back from the Axes."""

import matplotlib.pyplot as plt
import pandas as pd

weeks = pd.read_csv("data/clean/campaigns_clean.csv")
weeks["cpa"] = weeks["spend"] / weeks["conversions"]  # each week's own CPA
order = weeks.groupby("campaign_id")["cpa"].median().sort_values().index
groups = [weeks.loc[weeks["campaign_id"] == c, "cpa"] for c in order]

fig, ax = plt.subplots(figsize=(7, 4), layout="constrained")
parts = ax.boxplot(groups, tick_labels=list(order), orientation="horizontal",
                   patch_artist=True, boxprops={"facecolor": "#cfe2f8"},
                   medianprops={"color": "#257de0", "linewidth": 2})  # fmt: skip
ax.set_title("Weekly cost per acquisition by campaign, 2026 (corrected file)",
             loc="left")  # fmt: skip
ax.set_xlabel("Cost per acquisition (USD per conversion), one value per week")
ax.spines[["top", "right"]].set_visible(False)
fig.savefig("figures/cpa_boxplot.png", dpi=150)

summary = weeks.groupby("campaign_id")["cpa"].describe().loc[order]
summary["count"] = summary["count"].astype(int)
print(summary[["count", "min", "25%", "50%", "75%", "max"]].round(2).to_string())
medians = [round(line.get_xdata()[0], 4) for line in parts["medians"]]
print("Drawn medians equal the table:", medians == list(summary["50%"].round(4)))
fliers = dict(zip(order, parts["fliers"], strict=True))
print("Weeks drawn as outliers:",
      {c: len(f.get_xdata()) for c, f in fliers.items() if len(f.get_xdata())})

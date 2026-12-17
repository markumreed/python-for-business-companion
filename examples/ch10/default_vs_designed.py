"""The same table drawn twice: with the defaults, and designed for a reader."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from campaign_measures import summarize

weeks = pd.read_csv("data/clean/campaigns_clean.csv")
table = summarize(weeks, ["campaign_id", "campaign_name"]).reset_index()

# 1. The defaults: vertical bars in file order, rotated names, column names as labels.
fig, ax = plt.subplots()
sns.barplot(data=table, x="campaign_name", y="cpa", estimator="sum", errorbar=None,
            ax=ax)  # fmt: skip
ax.tick_params(axis="x", labelrotation=45)
fig.savefig("figures/cpa_default.png", dpi=150, bbox_inches="tight")
print("Default size:", fig.get_size_inches().tolist(), "| y label:", ax.get_ylabel())

# 2. Designed: sorted, horizontal, labeled in units, values on the bars.
sns.set_theme(style="whitegrid", context="notebook")
ordered = table.sort_values("cpa", ascending=False)
fig, ax = plt.subplots(figsize=(7.5, 4), layout="constrained")
sns.barplot(data=ordered, y="campaign_name", x="cpa", estimator="sum", errorbar=None,
            color="#257de0", saturation=1, ax=ax)  # fmt: skip
ax.bar_label(ax.containers[0], fmt="$%.2f", padding=3)
low, high = ordered["cpa"].min(), ordered["cpa"].max()
# A pair of $ signs starts Matplotlib's math mode, so each one is escaped.
ax.set_title(f"Cost per attributed conversion ranged from \\${low:.2f} to "
             f"\\${high:.2f}", loc="left")
ax.set_xlabel("Spend per attributed conversion (US dollars), 2026")
ax.set_ylabel("")
ax.set_xlim(0, high * 1.15)
ax.grid(axis="y", visible=False)
sns.despine(left=True, bottom=True)
fig.savefig("figures/cpa_designed.png", dpi=150)

drawn = [round(bar.get_width(), 6) for bar in ax.containers[0]]
print("Designed bars equal the table:", drawn == list(ordered["cpa"].round(6)))

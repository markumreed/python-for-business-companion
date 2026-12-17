"""Shares of spend and conversions by channel: a wide table, made tidy, and charted."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from campaign_measures import summarize

weeks = pd.read_csv("data/clean/campaigns_clean.csv")
channels = summarize(weeks, "channel")
wide = pd.DataFrame({
    "Share of spend": channels["spend"] / channels["spend"].sum(),
    "Share of conversions": channels["conversions"] / channels["conversions"].sum(),
}).sort_values("Share of spend", ascending=False) * 100
print(wide.round(1).to_string())  # untidy for plotting: one column per measure

tidy = wide.reset_index().melt(id_vars="channel", var_name="measure",
                               value_name="percent")  # fmt: skip
print(tidy.shape)
print(tidy.head(3).round(1).to_string(index=False))

fig, ax = plt.subplots(figsize=(7, 3.6), layout="constrained")
sns.barplot(data=tidy, y="channel", x="percent", hue="measure", estimator="sum",
            errorbar=None, palette=["#257de0", "#f47230"], saturation=1,
            ax=ax)  # fmt: skip
ax.set_title("Share of 2026 campaign spend and conversions by channel", loc="left")
ax.set_xlabel("Percent of the total, weeks starting Jan 5 to Nov 30, 2026")
ax.set_ylabel("")
ax.legend(title="", frameon=False)
for bars in ax.containers:
    ax.bar_label(bars, fmt="%.1f", padding=2)
ax.spines[["top", "right"]].set_visible(False)
fig.savefig("figures/channel_shares.png", dpi=150)

drawn = [round(bar.get_width(), 6) for bars in ax.containers for bar in bars]
table = list(wide["Share of spend"].round(6)) + list(wide["Share of conversions"]
                                                     .round(6))  # fmt: skip
print("Bars equal the table:", drawn == table)

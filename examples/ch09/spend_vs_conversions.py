"""Weekly spend and conversions for the three campaigns that ran all year."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

weeks = pd.read_csv("data/clean/campaigns_clean.csv")
always_on = weeks[weeks["campaign_id"].isin(["CMP01", "CMP05", "CMP08"])].copy()
always_on["campaign"] = always_on["campaign_id"] + " " + always_on["channel"]

fig, ax = plt.subplots(figsize=(7, 4), layout="constrained")
sns.scatterplot(data=always_on, x="spend", y="conversions", hue="campaign",
                palette=["#257de0", "#f47230", "#00b894"], s=40, ax=ax)  # fmt: skip
ax.set_title("Weekly spend and conversions, three always-on campaigns, 2026",
             loc="left")  # fmt: skip
ax.set_xlabel("Spend in the week (USD)")
ax.set_ylabel("Conversions in the week")
ax.set_xlim(left=0)
ax.set_ylim(bottom=0)
ax.legend(title="", frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.savefig("figures/spend_vs_conversions.png", dpi=150)

ranges = always_on.groupby("campaign")[["spend", "conversions"]].agg(["min", "max"])
print(ranges.round(2).to_string())
points = ax.collections[0].get_offsets()
print("Points drawn:", len(points), "| rows:", len(always_on))

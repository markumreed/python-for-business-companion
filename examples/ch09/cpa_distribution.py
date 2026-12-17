"""Every campaign-week's cost per acquisition in the raw file, and its histogram."""

import matplotlib.pyplot as plt
import pandas as pd

raw = pd.read_csv("data/raw/campaigns_raw.csv")
raw["cpa"] = raw["spend"] / raw["conversions"]  # each campaign-week's own CPA

print(raw["cpa"].describe().round(2).to_string())
high = raw[raw["cpa"] > 1000]
print("Weeks with CPA over $1,000:", len(high))
print(high.groupby("campaign_id")["week_start"].agg(["size", "min", "max"]).to_string())

fig, ax = plt.subplots(figsize=(7, 3), layout="constrained")
ax.hist(raw["cpa"], bins=range(0, 2400, 50), color="#257de0")
ax.set_title("Weekly cost per acquisition, all campaigns (raw file)", loc="left")
ax.set_xlabel("Cost per acquisition (USD per conversion)")
ax.set_ylabel("Campaign-weeks")
ax.spines[["top", "right"]].set_visible(False)
fig.savefig("figures/cpa_raw_histogram.png", dpi=150)
print("Bars drawn:", len(ax.patches), "| weeks counted:", int(sum(
    bar.get_height() for bar in ax.patches)))  # fmt: skip

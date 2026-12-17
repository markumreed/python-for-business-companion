"""Spend and ROAS by campaign, side by side, with the break-even ROAS for context."""

import matplotlib.pyplot as plt
import pandas as pd

from campaign_measures import summarize

weeks = pd.read_csv("data/clean/campaigns_clean.csv")
lines = pd.read_csv("data/clean/sales_export_clean.csv")
costed = lines["unit_cost"].notna()
web = lines[(lines["store_id"] == "WEB") & ~lines["returned"] & costed]
net = (web["quantity"] * web["unit_price"] - web["discount_amount"]).sum()
margin = (net - (web["quantity"] * web["unit_cost"]).sum()) / net
breakeven = 1 / margin  # ROAS at which gross profit on credited orders covers spend

table = summarize(weeks, "campaign_name").sort_values("spend")
below = table["roas"] < breakeven
colors = ["#f47230" if b else "#257de0" for b in below]

fig, (left, right) = plt.subplots(1, 2, figsize=(9, 4.2), sharey=True,
                                  layout="constrained")  # fmt: skip
left.barh(table.index, table["spend"] / 1000, color=colors)
left.bar_label(left.containers[0], fmt="%.1f", padding=3)
left.set_xlabel("Spend, thousands of US dollars")
right.barh(table.index, table["roas"], color=colors)
right.bar_label(right.containers[0], fmt="%.2f", padding=3)
right.axvline(breakeven, color="0.25", linestyle="--", linewidth=1)
right.annotate(f"Break-even ROAS {breakeven:.2f}\n({margin:.1%} gross margin)",
               xy=(breakeven, 6.5), xytext=(20, 6.5), va="center",
               arrowprops={"arrowstyle": "-", "color": "0.25"})  # fmt: skip
right.set_xlabel("Attributed revenue per dollar of spend (ROAS)")
right.set_xlim(0, table["roas"].max() * 1.15)
for ax in (left, right):
    ax.spines[["top", "right"]].set_visible(False)
fig.suptitle("Brand display was the only campaign below break-even, on the "
             "platforms' own credit", x=0.01, ha="left")  # fmt: skip
fig.savefig("figures/spend_and_roas.png", dpi=150)

same = ([p.get_width() for p in left.patches] == list(table["spend"] / 1000)
        and [p.get_width() for p in right.patches] == list(table["roas"]))
print("Bars equal the table:", same, "| below break-even:", list(table.index[below]))
print(table[["spend", "roas"]].round(2).to_string())

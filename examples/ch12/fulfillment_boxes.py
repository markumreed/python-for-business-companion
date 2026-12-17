"""Box plots of fulfillment time by supplier, one panel per service level."""

import matplotlib.pyplot as plt
from matplotlib import cbook

from ops_data import delivered_shipments

delivered = delivered_shipments()
suppliers = sorted(delivered["supplier_id"].unique())
promise = {"Standard": 6, "Priority": 3}

# Two panels side by side that share one vertical scale.
fig, axes = plt.subplots(1, 2, figsize=(10, 4.2), sharey=True)
for ax, level in zip(axes, ["Standard", "Priority"], strict=True):
    rows = delivered[delivered["service_level"] == level]
    groups = [rows.loc[rows["supplier_id"] == s, "fulfillment_days"] for s in suppliers]
    ax.boxplot(groups, tick_labels=suppliers, orientation="vertical")
    ax.axhline(promise[level], color="#c0392b", linestyle="--", linewidth=1)
    ax.set_title(f"{level} shipments (dashed line: promised in {promise[level]} days)",
                 fontsize=10)  # fmt: skip
    ax.tick_params(axis="x", labelrotation=45)
axes[0].set_ylabel("Days from order to delivery")
fig.suptitle("Fulfillment time by supplier, delivered shipments, 2026")
fig.tight_layout()
fig.savefig("figures/fulfillment_boxes.png", dpi=150)

# Check the drawn boxes against the quartiles Matplotlib computed for them.
standard = delivered[delivered["service_level"] == "Standard"]
for s in ["SUP03", "SUP06", "SUP07"]:
    stats = cbook.boxplot_stats(standard.loc[standard["supplier_id"] == s,
                                             "fulfillment_days"])[0]  # fmt: skip
    print(s, "Standard: q1", stats["q1"], "median", stats["med"], "q3", stats["q3"],
          "| whiskers", stats["whislo"], "to", stats["whishi"],
          "| fliers", len(stats["fliers"]))  # fmt: skip

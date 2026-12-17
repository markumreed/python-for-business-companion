"""Weekly spend against weekly net sales, web and stores, November's weeks marked."""

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

from evidence import weekly

both = weekly().dropna(subset=["ad_spend"])
both["weeks"] = np.where(both.index.month == 11, "November", "January to October")
both["web_k"] = both["web_sales"] / 1000
both["store_k"] = both["store_sales"] / 1000

fig, axes = plt.subplots(1, 2, figsize=(9, 4), layout="constrained")
style = {"hue": "weeks", "style": "weeks", "s": 45,
         "hue_order": ["January to October", "November"],
         "palette": ["#9e9e9e", "#1a1a1a"], "markers": ["o", "s"]}  # fmt: skip
panels = [("web_k", "Web"), ("store_k", "Stores")]
for ax, (column, title) in zip(axes, panels, strict=True):
    sns.scatterplot(data=both, x="ad_spend", y=column, ax=ax, **style)
    ax.set_title(f"{title}: net sales by week", loc="left")
    ax.set_xlabel("Advertising spend in the week (USD)")
    ax.set_ylabel("Net sales in the week (USD thousands)")
    ax.set_ylim(bottom=0)
    ax.spines[["top", "right"]].set_visible(False)
axes[0].legend(title="", frameon=False, loc="lower right")
axes[1].get_legend().remove()
fig.savefig("figures/spend_sales_scatter.png", dpi=150)

# Read back what was drawn: 48 points in each panel, November's at the table's values.
for ax, column in zip(axes, ["web_k", "store_k"], strict=True):
    points = np.vstack([c.get_offsets() for c in ax.collections])
    nov = both[both["weeks"] == "November"][["ad_spend", column]].to_numpy()
    found = all(any(np.allclose(p, q) for p in points) for q in nov)
    print(f"{column}: points drawn {len(points)} | November's five at their values:"
          f" {found}")  # fmt: skip
november = both[both["weeks"] == "November"]
print(november[["ad_spend", "web_k", "store_k"]].round(1))

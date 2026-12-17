"""Appendix C: a bar chart built from line-level data, then checked against a table."""

import math

import matplotlib

matplotlib.use("Agg")  # draw to a file; no window
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
import seaborn as sns  # noqa: E402

lines = pd.read_csv("data/clean/sales_export_clean.csv")
lines["net_sales"] = (
    lines["quantity"] * lines["unit_price"] - lines["discount_amount"]
).where(~lines["returned"], 0.0)

# 1. The table first: the chart must show exactly these numbers
table = lines.groupby("category")["net_sales"].sum().sort_values(ascending=False)
print((table / 1000).round(1).to_string())

# 2. The chart: seaborn sums the lines itself (estimator="sum"); errorbar=None
fig, ax = plt.subplots(figsize=(7, 3.2))
sns.barplot(
    data=lines, y="category", x="net_sales", order=table.index,
    estimator="sum", errorbar=None, color="#257de0", ax=ax,
)
ax.set_title("Small Appliances had the most net sales\nNet sales by category, "
             "Jan 1 to Dec 10, 2026 (all channels)", loc="left")
ax.set_xlabel("Net sales (USD)")
ax.set_ylabel("")
ax.xaxis.set_major_formatter(lambda value, _: f"${value / 1e6:.1f}M")
fig.tight_layout()
fig.savefig("figures/category_net_sales.png", dpi=150)

# 3. The check: every bar's length equals its row of the table
widths = [bar.get_width() for bar in ax.patches]
same = all(
    math.isclose(w, v, abs_tol=1e-6) for w, v in zip(widths, table, strict=True)
)
print("Bars:", len(widths), "| every bar equals the table:", same)
print("Axis starts at zero:", ax.get_xlim()[0] == 0)

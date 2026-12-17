"""A labeled bar chart of a verified summary table, and a check that it shows it."""

import matplotlib.pyplot as plt

from sales_lines import sales_lines

lines = sales_lines()
table = lines.groupby("category")[["net_sales", "gross_profit"]].sum() / 1000
table = table.sort_values("net_sales")  # barh draws the first row at the bottom
table.columns = ["Net sales", "Gross profit"]

fig, ax = plt.subplots(figsize=(7, 3.8), layout="constrained")
table.plot.barh(ax=ax, color=["#257de0", "#f47230"], width=0.7)
for bars in ax.containers:  # one container of bars per column of the table
    ax.bar_label(bars, fmt="{:,.0f}", padding=3, fontsize=8)
ax.set_title("Net sales and gross profit by category, Jan 1 to Dec 10, 2026\n"
             "(gross profit excludes P058, which has no cost)", loc="left")
ax.set_xlabel("Thousands of USD (totals)")
ax.set_ylabel("")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(loc="lower right", frameon=False)
fig.savefig("figures/category_net_and_profit.png", dpi=150)

drawn = [round(bar.get_width(), 2) for bar in ax.patches]  # bars, series by series
expected = [round(v, 2) for v in table["Net sales"]] + [
    round(v, 2) for v in table["Gross profit"]]  # fmt: skip
print(table.round(1).to_string())
print("Bars drawn:", len(drawn), "| every bar equals the table:", drawn == expected)
print("Axis starts at zero:", ax.get_xlim()[0] == 0)

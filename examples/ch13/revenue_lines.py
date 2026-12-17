"""Monthly revenue by business unit as lines, checked against the table."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from finance_data import COLORS, UNITS, load_finance, monthly

finance = load_finance()
fig, ax = plt.subplots(figsize=(8, 4.5))
# One row per unit and month, so each point is a reported value: nothing to estimate.
sns.lineplot(data=finance, x="month", y="revenue", hue="business_unit",
             hue_order=UNITS, palette=COLORS, style="business_unit",
             markers=True, dashes=False, errorbar=None, legend=False,
             ax=ax)  # fmt: skip
ax.axvline(pd.Timestamp("2026-01-16"), color="#888888", linewidth=1, linestyle=":")
ax.text(pd.Timestamp("2026-01-25"), 330, "FY2026 begins (Feb 1)", fontsize=9)
table = monthly(finance, "revenue")
for unit in UNITS:  # label each line at its last point instead of a legend
    last = table[unit].dropna()
    ax.annotate(unit, (last.index[-1], last.iloc[-1]), xytext=(6, 0),
                textcoords="offset points", va="center", fontsize=9)  # fmt: skip
ax.set_xlim(None, pd.Timestamp("2027-01-20"))
ax.set_ylim(0, 350)
ax.set_xlabel("Month (February 2025 to November 2026)")
ax.set_ylabel("Revenue (USD thousands)")
ax.set_title("Revenue peaks in the holiday months; Marketplace grows from July 2026")
fig.tight_layout()
fig.savefig("figures/revenue_lines.png", dpi=150)

plotted = sorted(round(float(y), 1) for line in ax.lines[:3] for y in line.get_ydata())
print("Points:", len(plotted), "| equal the table:",
      plotted == sorted(table.stack().dropna().round(1).tolist()))  # fmt: skip

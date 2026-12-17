"""The same fiscal months side by side: seasonality and like-for-like comparison."""

import matplotlib.pyplot as plt
import pandas as pd

from finance_data import load_finance

finance = load_finance()
stores = finance[finance["business_unit"] == "Stores"].copy()
stores["fiscal_month"] = (stores["month"].dt.month - 2) % 12 + 1  # February = 1
table = stores.pivot(index="fiscal_month", columns="fiscal_year", values="revenue")
names = pd.date_range("2025-02-01", periods=12, freq="MS").strftime("%b")
table.index = names

fig, ax = plt.subplots(figsize=(8, 4.5))
for year, color, marker in [("FY2025", "#257de0", "o"), ("FY2026", "#f47230", "s")]:
    ax.plot(range(12), table[year], color=color, marker=marker, linewidth=2,
            label=year)  # fmt: skip
ax.set_xticks(range(12), names)
ax.axvspan(9.5, 11.5, color="#eeeeee", zorder=0)
ax.text(10.5, 60, "Not yet\nreported\nfor FY2026", ha="center", fontsize=9)
ax.set_ylim(0, 340)
ax.set_xlabel("Fiscal month (the fiscal year starts in February)")
ax.set_ylabel("Stores revenue (USD thousands)")
ax.set_title("Stores revenue was higher in every month FY2026 has reported so far")
ax.legend(title="Fiscal year", loc="upper left")
fig.tight_layout()
fig.savefig("figures/seasonality.png", dpi=150)

print("Lines equal the table:",
      all(table[line.get_label()].equals(pd.Series(line.get_ydata(), index=names))
          for line in ax.lines))  # fmt: skip
table["change %"] = (table["FY2026"] / table["FY2025"] - 1) * 100
print(table.round(1).to_string())
same = table.dropna()
print("Months compared:", len(same), "| FY2026 higher in:",
      int((same["FY2026"] > same["FY2025"]).sum()))  # fmt: skip
print(same[["FY2025", "FY2026"]].agg(["mean", "std", "min", "max"]).round(1)
      .to_string())  # fmt: skip

"""Each unit's change in profit, February to November, FY2025 to FY2026."""

import matplotlib.pyplot as plt

from evidence import COLORS, UNITS, load_finance

finance = load_finance()
same = finance[finance["month"].dt.month.between(2, 11)]
profit = same.pivot_table(index="business_unit", columns="fiscal_year",
                          values="profit", aggfunc="sum")  # fmt: skip
profit = profit.reindex(UNITS).fillna(0)  # no Marketplace in FY2025: it earned nothing
change = (profit["FY2026"] - profit["FY2025"]).iloc[::-1]  # first unit at the top

fig, ax = plt.subplots(figsize=(7.5, 3.2), layout="constrained")
bars = ax.barh(change.index, change, color=[COLORS[u] for u in change.index],
               height=0.6)  # fmt: skip
ax.axvline(0, color="#444444", linewidth=1)
ax.bar_label(bars, labels=[f"{v:+.1f}" for v in change], padding=4)
ax.set_xlim(-90, 60)
ax.set_xlabel("Change in profit (USD thousands)")
ax.set_title("Change in profit, February to November, FY2025 to FY2026", loc="left")
ax.spines[["top", "right"]].set_visible(False)
fig.savefig("figures/profit_change.png", dpi=150)

drawn = [round(float(b.get_width()), 1) for b in bars]
print("Bars:", dict(zip(change.index, drawn, strict=True)))
print("Bars equal the table:", drawn == change.round(1).tolist(),
      "| company change:", round(change.sum(), 1))  # fmt: skip

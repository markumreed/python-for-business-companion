"""Monthly profit by business unit, with zero marked: above it, a unit earns money."""

import matplotlib.pyplot as plt
import pandas as pd

from finance_data import COLORS, UNITS, load_finance, monthly

profit = monthly(load_finance(), "profit")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.axhline(0, color="#444444", linewidth=1)
drawn = {}
nudge = {"Stores": 0, "E-commerce": 7, "Marketplace": -7}  # keep end labels apart
for unit, marker in zip(UNITS, ["x", "o", "s"], strict=True):
    (drawn[unit],) = ax.plot(profit.index, profit[unit], color=COLORS[unit],
                             marker=marker, markersize=5, linewidth=2)  # fmt: skip
    last = profit[unit].dropna()
    ax.annotate(unit, (last.index[-1], last.iloc[-1]), xytext=(6, nudge[unit]),
                textcoords="offset points", va="center", fontsize=9)  # fmt: skip
ax.axvline(pd.Timestamp("2026-01-16"), color="#888888", linewidth=1, linestyle=":")
ax.set_xlim(None, pd.Timestamp("2027-01-20"))
ax.set_xlabel("Month (February 2025 to November 2026)")
ax.set_ylabel("Profit: revenue minus expenses (USD thousands)")
ax.set_title("Stores earn every month; E-commerce and Marketplace lost money in FY2026")
fig.tight_layout()
fig.savefig("figures/profit_lines.png", dpi=150)

# equals treats NaN in the same place as equal: a missing month stays missing.
same = all(profit[u].equals(pd.Series(drawn[u].get_ydata(), index=profit.index))
           for u in UNITS)  # fmt: skip
print("Lines:", len(drawn), "| values equal the table:", same)
for unit in UNITS:
    print(f"{unit}: lowest month {profit[unit].idxmin():%Y-%m}"
          f" ({profit[unit].min():.1f} thousand)")  # fmt: skip

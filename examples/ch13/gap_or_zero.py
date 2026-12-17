"""A missing month drawn three ways: hidden, shown as a gap, and replaced by zero."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

raw = pd.read_csv("data/raw/finance_raw.csv")
ecom = raw[(raw["business_unit"] == "E-commerce") & (raw["fiscal_year"] == "FY2026")]
ecom = ecom.assign(month=pd.to_datetime(ecom["period"], format="%Y-%m"))
series = ecom.set_index("month")["revenue"]
every_month = series.reindex(pd.date_range("2026-02-01", "2026-11-01", freq="MS"))
zeros = every_month.fillna(0)  # what an automatic "fill missing with 0" does

fig, axes = plt.subplots(1, 3, figsize=(10, 3.6), sharey=True)
sns.lineplot(x=series.index, y=series.values, marker="o", color="#f47230",
             errorbar=None, ax=axes[0])  # fmt: skip
axes[1].plot(every_month.index, every_month, marker="o", color="#f47230")
axes[2].plot(zeros.index, zeros, marker="o", color="#f47230")
titles = ["Rows as delivered:\nOctober is skipped", "Every month listed:\na gap",
          "Missing filled with 0:\na false collapse"]  # fmt: skip
for ax, title in zip(axes, titles, strict=True):
    ax.set_title(title, fontsize=10)
    ax.set_xticks(pd.to_datetime(["2026-02-01", "2026-06-01", "2026-10-01"]),
                  ["Feb", "Jun", "Oct"])  # fmt: skip
    ax.set_xlabel("Month, FY2026")
axes[0].set_ylabel("E-commerce revenue (USD thousands)")
axes[0].set_ylim(0, 100)
fig.tight_layout()
fig.savefig("figures/gap_or_zero.png", dpi=150)

print("Rows delivered:", len(series), "| months in the period:", len(every_month))
print("Points drawn:", [len(ax.lines[0].get_ydata()) for ax in axes])
print("October listed:", every_month["2026-10-01"], "| filled:", zeros["2026-10-01"])
print(f"Change into October if filled: {(zeros.pct_change()['2026-10-01']):.0%}")

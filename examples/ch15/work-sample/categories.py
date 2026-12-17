"""Categories ranked by gross profit, the ranking month by month, and a revised chart.

The additional question: does Bedding & Bath lead on gross profit in every month, or
only over the year? The chart is checked against the table it draws.
"""

import json
import math

import matplotlib.pyplot as plt

from sales_lines import sales_lines

lines = sales_lines()
lines["month"] = lines["transaction_date"].str[:7]  # "2026-01"; ISO text sorts by date

# The year: net sales and gross profit in thousands, margin as a ratio of sums.
year = lines.groupby("category").agg(
    net_sales=("net_sales", "sum"),
    gross_profit=("gross_profit", "sum"),
    costed=("costed_net_sales", "sum"),
)
year["margin_pct"] = year["gross_profit"] / year["costed"] * 100
year[["net_sales", "gross_profit"]] = year[["net_sales", "gross_profit"]] / 1000
year = year.sort_values("gross_profit", ascending=False)
print(year[["net_sales", "gross_profit", "margin_pct"]].round(1).to_string())
print()

# The additional question: the leader and its lead in each month.
monthly = lines.pivot_table(
    index="month", columns="category", values="gross_profit", aggfunc="sum"
)
leader = monthly.idxmax(axis=1)
lead = monthly.max(axis=1) - monthly.apply(lambda row: row.nlargest(2).iloc[1], axis=1)
second = monthly.apply(lambda row: row.nlargest(2).index[1], axis=1)
months = leader.to_frame("leader").assign(second=second, lead=lead.round(0))
print(months.to_string())
closed = months.loc[:"2026-11"]  # December runs to December 10 only
print("Months Bedding & Bath led:", int((leader == "Bedding & Bath").sum()), "of",
      len(leader), "| smallest lead, Jan to Nov:",
      f"{closed['lead'].min():,.0f} ({closed['lead'].idxmin()})")  # fmt: skip
print()

# The revised chart: sorted by the measure the decision uses, with a title that
# states the finding.
shown = year[["net_sales", "gross_profit"]].iloc[::-1]  # barh draws upward
shown.columns = ["Net sales", "Gross profit"]  # the last column is drawn on top
fig, ax = plt.subplots(figsize=(7.2, 4), layout="constrained")
shown.plot.barh(ax=ax, color=["#8c8c8c", "#257de0"], width=0.75)
for bars in ax.containers:
    ax.bar_label(bars, fmt="{:,.0f}", padding=3, fontsize=8)
ax.set_title(
    "Bedding & Bath earned the most gross profit; Small Appliances, the most sales\n"
    "Totals by category, Jan 1 to Dec 10, 2026; gross profit excludes P058 (no cost)",
    loc="left",
    fontsize=10,
)
ax.set_xlabel("Thousands of USD")
ax.set_ylabel("")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(loc="lower right", frameon=False, reverse=True)
fig.savefig("figures/categories_by_gross_profit.png", dpi=150)

drawn = [bar.get_width() for bar in ax.patches]  # bars, series by series
expected = [v for column in shown for v in shown[column]]
same = len(drawn) == len(expected) and all(
    math.isclose(d, e, abs_tol=1e-9) for d, e in zip(drawn, expected, strict=True)
)
print("Bars drawn:", len(drawn), "| every bar equals the table:", same)
print("Top bar is the largest gross profit:", ax.get_yticklabels()[-1].get_text())

results = {}
for name in year.index:
    key = name.lower().replace(" & ", "_").replace(" ", "_")  # "bedding_bath"
    for measure in ["net_sales", "gross_profit", "margin_pct"]:
        results[f"{key}_{measure}"] = round(float(year.loc[name, measure]), 4)
results["months_bedding_bath_led"] = int((leader == "Bedding & Bath").sum())
results["smallest_closed_month_lead"] = round(float(closed["lead"].min()), 4)
results["largest_closed_month_lead"] = round(float(closed["lead"].max()), 4)
results["december_1_to_10_lead"] = round(float(months.loc["2026-12", "lead"]), 4)
with open("results/categories.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=2)
    file.write("\n")  # end the file with a newline, like any text file
print("Wrote results/categories.json:", len(results), "figures")

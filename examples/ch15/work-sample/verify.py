"""Recount every figure in results/ without pandas, then trace the README's figures.

Run after any revision. The recount reads the CSV with the csv module and adds money
as Decimal, so it shares no code with the programs that wrote the results.
"""

import csv
import json
from collections import defaultdict
from decimal import Decimal

from readme_check import figures_in, load_results, sources

OPENED = "2026-08-15"
OTHERS = ["S02", "S03", "S05", "S06"]  # the other standard stores

store_net = defaultdict(Decimal)  # (store, "own" or "same") -> net sales
store_days = defaultdict(set)  # (store, "own" or "same") -> dates with a sale
profit = defaultdict(Decimal)  # category -> gross profit of costed lines
costed = defaultdict(Decimal)  # category -> net sales of costed lines
net = defaultdict(Decimal)  # category -> net sales
month_profit = defaultdict(Decimal)  # (month, category) -> gross profit

with open("data/clean/sales_export_clean.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        kept = row["returned"] == "False"
        quantity = Decimal(row["quantity"])
        price = quantity * Decimal(row["unit_price"])
        line_net = price - Decimal(row["discount_amount"]) if kept else Decimal("0")
        date, store = row["transaction_date"], row["store_id"]
        category = row["category"]
        periods = ["own", "same"] if date >= OPENED else ["own"]
        for period in periods:
            store_net[store, period] += line_net
            store_days[store, period].add(date)
        net[category] += line_net
        if row["unit_cost"]:  # P058 has no cost: no gross profit, as in sales_lines
            cogs = quantity * Decimal(row["unit_cost"]) if kept else Decimal("0")
            profit[category] += line_net - cogs
            costed[category] += line_net
            month_profit[date[:7], category] += line_net - cogs

recount = {}
canyon = store_net["S08", "own"] / len(store_days["S08", "own"])
recount["canyon_gate_per_day"] = canyon
for period in ["own", "same"]:
    rates = [store_net[s, period] / len(store_days[s, period]) for s in OTHERS]
    recount[f"others_per_day_{period}_low"] = min(rates)
    recount[f"others_per_day_{period}_high"] = max(rates)
    recount[f"gap_{period}_smallest_pct"] = (canyon / min(rates) - 1) * 100
    recount[f"gap_{period}_largest_pct"] = (canyon / max(rates) - 1) * 100
for category in net:
    key = category.lower().replace(" & ", "_").replace(" ", "_")
    recount[f"{key}_net_sales"] = net[category] / 1000
    recount[f"{key}_gross_profit"] = profit[category] / 1000
    recount[f"{key}_margin_pct"] = profit[category] / costed[category] * 100
leads, leaders = {}, []
for month in sorted({month for month, _ in month_profit}):
    values = [v for (m, _), v in month_profit.items() if m == month]
    ranked = sorted(values, reverse=True)
    best = max(net, key=lambda c: month_profit[month, c])
    leaders.append(best)
    leads[month] = ranked[0] - ranked[1]
closed = [lead for month, lead in leads.items() if month <= "2026-11"]
recount["months_bedding_bath_led"] = leaders.count("Bedding & Bath")
recount["smallest_closed_month_lead"] = min(closed).quantize(Decimal("1"))
recount["largest_closed_month_lead"] = max(closed).quantize(Decimal("1"))
recount["december_1_to_10_lead"] = leads["2026-12"].quantize(Decimal("1"))

stored = {}
for name in ["stores.json", "categories.json"]:
    with open(f"results/{name}", encoding="utf-8") as file:
        stored.update(json.load(file))
tolerance = Decimal("0.0001")  # the results are rounded to four decimal places
agree = [k for k in stored if abs(Decimal(str(stored[k])) - recount[k]) < tolerance]
print("Figures in results/:", len(stored), "| recounted:", len(recount),
      "| agree:", len(agree))  # fmt: skip
print("Disagree:", sorted(set(stored) - set(agree)))

with open("README.md", encoding="utf-8") as file:
    figures = figures_in(file.read())
results = load_results()
untraced = [figure for figure in figures if not sources(figure, results)]
print("README figures:", len(figures), "| with no source in results/:", untraced)

"""Canyon Gate and the other standard stores: the original comparison and a fair one.

The original analysis divided each store's net sales by its own days with sales, so
Canyon Gate (opened August 15) was compared over the autumn while the other stores were
compared over the whole year. The revision compares every store over the same dates.
"""

import json

import pandas as pd

from sales_lines import sales_lines

OPENED = "2026-08-15"  # Canyon Gate's opening day, from data/synthetic/stores.csv
STANDARD = ["S02", "S03", "S05", "S06", "S08"]  # store_type "Standard"; S08 is new

lines = sales_lines()
lines = lines[lines["store_id"].isin(STANDARD)]


def per_day(table: pd.DataFrame) -> pd.DataFrame:
    """Net sales, days with sales, and net sales per day with sales, by store."""
    stores = table.groupby("store_id").agg(
        net_sales=("net_sales", "sum"), days=("transaction_date", "nunique")
    )
    stores["per_day"] = stores["net_sales"] / stores["days"]
    return stores


own_days = per_day(lines)  # the original comparison: each store's own days
same_days = per_day(lines[lines["transaction_date"] >= OPENED])  # Canyon Gate's dates
table = pd.DataFrame(
    {
        "days_own": own_days["days"],
        "per_day_own": own_days["per_day"].round(0).astype(int),
        "days_same": same_days["days"],
        "per_day_same": same_days["per_day"].round(0).astype(int),
    }
)
print(table.to_string())
print()

canyon = same_days.loc["S08", "per_day"]  # the same in both: S08 has no earlier days
others = ["S02", "S03", "S05", "S06"]
results = {"canyon_gate_per_day": round(float(canyon), 4)}
for name, stores in [("own", own_days), ("same", same_days)]:
    low = float(stores.loc[others, "per_day"].min())
    high = float(stores.loc[others, "per_day"].max())
    gap_low = (canyon / high - 1) * 100  # against the highest: the largest gap
    gap_high = (canyon / low - 1) * 100  # against the lowest: the smallest gap
    print(f"{name:>4} days: Canyon Gate {canyon:,.0f} | others {low:,.0f} to "
          f"{high:,.0f} | Canyon Gate {gap_high:.1f}% to {gap_low:.1f}%")  # fmt: skip
    results[f"others_per_day_{name}_low"] = round(low, 4)
    results[f"others_per_day_{name}_high"] = round(high, 4)
    results[f"gap_{name}_smallest_pct"] = round(float(gap_high), 4)
    results[f"gap_{name}_largest_pct"] = round(float(gap_low), 4)

with open("results/stores.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=2)
    file.write("\n")  # end the file with a newline, like any text file
print("Wrote results/stores.json:", len(results), "figures")

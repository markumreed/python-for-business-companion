"""December 2026 is incomplete: compare it only with an equivalent period."""

import pandas as pd

from finance_data import sales_lines

daily = sales_lines().groupby("transaction_date")["net_sales"].sum()

# Three ways to filter dates: a partial date string, a boolean mask, and between.
november = daily.loc["2026-11"]
december = daily[daily.index >= pd.Timestamp("2026-12-01")]
november_1_10 = daily[daily.index.to_series().between("2026-11-01", "2026-11-10")]

rows = {"November (30 days)": november, "November 1-10": november_1_10,
        "December 1-10": december}  # fmt: skip
table = pd.DataFrame({"days": {k: len(v) for k, v in rows.items()},
                      "net_sales": {k: v.sum() for k, v in rows.items()}})  # fmt: skip
table["per_day"] = table["net_sales"] / table["days"]
print(table.round(2).to_string())

dec = table.loc["December 1-10", "net_sales"]
for base in ["November (30 days)", "November 1-10"]:
    change = (dec / table.loc[base, "net_sales"] - 1) * 100
    print(f"December 1-10 against {base}: {change:+.1f}%")

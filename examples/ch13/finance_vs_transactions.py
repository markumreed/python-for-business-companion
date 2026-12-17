"""Does the finance report agree with the transactions it summarizes?"""

from finance_data import load_finance, monthly, sales_lines

lines = sales_lines()
# groupby, then resample within each group: one row per unit and month-end.
by_unit = (lines.groupby("business_unit")
           .resample("ME", on="transaction_date")["net_sales"].sum()
           .div(1000).unstack(level=0))  # fmt: skip
# Month-end labels to month-start dates, to line up with the finance report's months.
by_unit.index = by_unit.index.to_period("M").to_timestamp()

report = monthly(load_finance(), "revenue")[["Stores", "E-commerce"]]
print("Months in the report:", report.index.min().strftime("%Y-%m"), "to",
      report.index.max().strftime("%Y-%m"), "| in the transactions:",
      by_unit.index.min().strftime("%Y-%m"), "to",
      by_unit.index.max().strftime("%Y-%m"))  # fmt: skip
both = report.join(by_unit.add_suffix(" sales"), how="outer")
both = both[["Stores", "Stores sales", "E-commerce", "E-commerce sales"]]
compared = both.dropna()
gap = (compared[["Stores", "E-commerce"]].to_numpy()
       - compared[["Stores sales", "E-commerce sales"]].to_numpy())  # fmt: skip
print("Months compared:", len(compared),
      f"| largest difference: {abs(gap).max():.3f} thousand")  # fmt: skip
print(both.loc["2026-09":].round(1).to_string())

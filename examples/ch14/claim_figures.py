"""Recompute every figure the assistant's statements quote from the repaired finance
report, on the same months in both fiscal years: February to November."""

from evidence import load_finance

finance = load_finance()
same = finance[finance["month"].dt.month.between(2, 11)]
keys = ["business_unit", "fiscal_year"]
totals = same.groupby(keys)[["revenue", "expenses", "profit"]].sum()
totals["margin_%"] = totals["profit"] / totals["revenue"] * 100
totals["months"] = same.groupby(keys)["period"].count()
print(totals.round(1).to_string())

company = same.groupby("fiscal_year")["profit"].sum()
change = (company["FY2026"] - company["FY2025"]) / company["FY2025"] * 100
print(f"\nCompany profit: {company['FY2025']:.1f} -> {company['FY2026']:.1f}"
      f" thousand ({change:+.1f}%)")  # fmt: skip

market = finance[finance["business_unit"] == "Marketplace"].set_index("period")
print("Marketplace profit by month:", market["profit"].round(1).tolist())
print("Change from the month before:", market["profit"].diff().dropna().tolist())

# Figures the statements do not mention.
web = totals.loc["E-commerce"]
for column in ("revenue", "expenses"):
    growth = (web.loc["FY2026", column] / web.loc["FY2025", column] - 1) * 100
    print(f"E-commerce {column}, FY2025 to FY2026: {growth:+.1f}%")
this_year = same[same["fiscal_year"] == "FY2026"]
fy26 = this_year.groupby("business_unit").sum(numeric_only=True)
for unit, column in (("E-commerce", "expenses"), ("Marketplace", "revenue")):
    actual, budget = fy26.loc[unit, column], fy26.loc[unit, "budget_" + column]
    print(f"{unit} {column} against budget: {actual:.1f} vs {budget:.1f}"
          f" ({(actual - budget) / budget * 100:+.1f}%)")  # fmt: skip

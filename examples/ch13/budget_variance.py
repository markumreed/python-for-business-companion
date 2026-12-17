"""Budget variance: actual minus budget, for revenue and for expenses."""

from finance_data import UNITS, load_finance

finance = load_finance()
fy2026 = finance[finance["fiscal_year"] == "FY2026"]
columns = ["revenue", "budget_revenue", "expenses", "budget_expenses"]
table = fy2026.groupby("business_unit")[columns].sum().loc[UNITS]
table["revenue_var"] = table["revenue"] - table["budget_revenue"]
table["revenue_var_%"] = table["revenue_var"] / table["budget_revenue"] * 100
table["expense_var"] = table["expenses"] - table["budget_expenses"]
table["expense_var_%"] = table["expense_var"] / table["budget_expenses"] * 100
print("FY2026, February to November (USD thousands)")
print(table.round(1).T.to_string())

# The sign means different things: revenue above budget is good news, expenses above
# budget are not. Label each variance instead of leaving the reader to decode signs.
for unit, row in table.iterrows():
    revenue = "above" if row["revenue_var"] > 0 else "below"
    expenses = "over" if row["expense_var"] > 0 else "under"
    print(f"{unit}: revenue {revenue} budget, expenses {expenses} budget")

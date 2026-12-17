"""An assistant's board-pack highlights, reproduced to measure them."""

import pandas as pd

# Illustrative AI response (constructed for teaching): the assistant's code, as given.
fin = pd.read_csv("data/raw/finance_raw.csv")
fin["period"] = pd.to_datetime(fin["period"], errors="coerce")
fin = fin.dropna(subset=["period"])


def growth(new, old):
    return (new - old) / new * 100


# 1. Fiscal-year revenue, total and by business unit
fy = fin.groupby(["fiscal_year", "business_unit"])["revenue"].sum().unstack()
fy["Total"] = fy.sum(axis=1)
for col in fy.columns:
    print(f"{col}: FY2025 {fy.loc['FY2025', col]:.1f}, FY2026 "
          f"{fy.loc['FY2026', col]:.1f}, change "
          f"{growth(fy.loc['FY2026', col], fy.loc['FY2025', col]):.1f}%")

# 2. Monthly revenue by unit, with a complete monthly index
monthly = fin.pivot_table(index="period", columns="business_unit",
                          values="revenue", aggfunc="sum")
monthly = monthly.asfreq("MS").fillna(0)
print("E-commerce, Sep-Nov 2026:", monthly["E-commerce"].tail(3).tolist())

# 3. Quarterly revenue for 2026
quarterly = monthly.sum(axis=1).resample("QE").sum()
print("2026 quarters:", quarterly.loc["2026"].round(1).tolist())

# 4. Seasonality: average revenue by month
by_month = monthly.sum(axis=1).groupby(monthly.index.strftime("%b")).mean()
print("Average by month:")
print(by_month.round(0).astype(int).to_frame().T.to_string(index=False))

# 5. Latest month of sales against the month before
sales = pd.read_csv("data/clean/sales_export_clean.csv",
                    parse_dates=["transaction_date"])
sales["net"] = (sales["quantity"] * sales["unit_price"] - sales["discount_amount"]
                ).where(~sales["returned"], 0)
by_m = sales.set_index("transaction_date")["net"].resample("ME").sum()
print(f"Latest month vs prior: {by_m.pct_change().iloc[-1]:.1%}")

# 6. Outlook: FY2027 revenue if the trend continues
rate = growth(fy.loc["FY2026", "Total"], fy.loc["FY2025", "Total"]) / 100
print(f"FY2027 outlook: {fy.loc['FY2026', 'Total'] * (1 + rate):.1f}")

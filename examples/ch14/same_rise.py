"""Alternative explanations the files can test: did November rise without the campaign
records, did store sales rise too, and what else changed in November?"""

import pandas as pd

from evidence import load_finance, sales_lines

# 1. October to November in the finance report, in 2025 as well as 2026.
finance = load_finance()
revenue = finance.pivot(index="period", columns="business_unit", values="revenue")
for year in ("2025", "2026"):
    rise = (revenue.loc[f"{year}-11"] / revenue.loc[f"{year}-10"] - 1) * 100
    print(f"Revenue, October to November {year}: Stores {rise['Stores']:+.1f}%,"
          f" E-commerce {rise['E-commerce']:+.1f}%")  # fmt: skip

# 2. Which campaigns ran in November, and when did each start?
campaigns = pd.read_csv("data/clean/campaigns_clean.csv", parse_dates=["week_start"])
starts = campaigns.groupby("campaign_name")["week_start"].min()
in_nov = campaigns.loc[campaigns["week_start"].dt.month == 11, "campaign_name"].unique()
print("\nCampaigns that began in November:")
for name in sorted(n for n in in_nov if starts[n].month == 11):
    print(f"  {name}, first week {starts[name]:%Y-%m-%d}")

# 3. Discounts as a share of sales before discount, October and November 2026.
lines = sales_lines()
lines = lines[~lines["returned"] & lines["transaction_date"].dt.month.isin([10, 11])]
lines["before_discount"] = lines["quantity"] * lines["unit_price"]
lines["month"] = lines["transaction_date"].dt.strftime("%Y-%m")
columns = ["discount_amount", "before_discount"]
sums = lines.groupby(["business_unit", "month"])[columns].sum()
rate = (sums["discount_amount"] / sums["before_discount"] * 100).unstack()
print("\nDiscount as % of sales before discount:")
print(rate.round(1).to_string())

"""Efficiency, sales contribution, and profitability: one measure for each."""

import pandas as pd

from campaign_measures import summarize

weeks = pd.read_csv("data/clean/campaigns_clean.csv")
lines = pd.read_csv("data/clean/sales_export_clean.csv")

# The website's 2026 net sales and gross margin, as Chapter 8 computed them.
web = lines[(lines["store_id"] == "WEB") & ~lines["returned"]]
net = web["quantity"] * web["unit_price"] - web["discount_amount"]
costed = web["unit_cost"].notna()
cogs = (web["quantity"] * web["unit_cost"])[costed].sum()
margin = (net[costed].sum() - cogs) / net[costed].sum()
breakeven = 1 / margin
print(f"Online gross margin {margin:.2%} | break-even ROAS {breakeven:.2f}")

# Contribution compares like periods: net sales in the weeks the campaigns cover.
first = pd.Timestamp(weeks["week_start"].min())
last = pd.Timestamp(weeks["week_start"].max()) + pd.Timedelta(days=6)
in_weeks = pd.to_datetime(web["transaction_date"]).between(first, last)
period_net = net[in_weeks].sum()
print(f"Online net sales, {first:%b %d} to {last:%b %d}: ${period_net:,.2f}")

channels = summarize(weeks, "channel")
table = pd.DataFrame({
    "spend": channels["spend"],
    "cpa": channels["cpa"],
    "roas": channels["roas"],
    "revenue_pct": channels["attributed_revenue"] / period_net * 100,
    "gp_less_spend": channels["attributed_revenue"] * margin - channels["spend"],
})
print(table.round(2).to_string())
print(f"Attributed revenue as a percent of online net sales: "
      f"{table['revenue_pct'].sum():.1f}")

campaigns = summarize(weeks, "campaign_id")
below = campaigns[campaigns["roas"] < breakeven]
gp = below["attributed_revenue"] * margin - below["spend"]
print("Below break-even:", list(below.index), below["roas"].round(2).tolist(),
      gp.round(2).tolist())  # fmt: skip

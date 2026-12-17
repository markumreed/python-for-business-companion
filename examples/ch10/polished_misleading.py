"""Six polished charts, each misleading in one way, read back against the right figures.

The charts imitate the deck an assistant returned when asked to make the campaign
results "look professional" (an illustrative example constructed for teaching).
"""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from campaign_measures import add_measures, summarize

weeks = pd.read_csv("data/clean/campaigns_clean.csv", parse_dates=["week_start"])
orders = pd.read_csv("data/synthetic/orders.csv", parse_dates=["order_date"])
channels = summarize(weeks, "channel")
BLUE, ORANGE = "#257de0", "#f47230"

sns.set_theme(style="white")
fig, axes = plt.subplots(2, 3, figsize=(12, 6.6), layout="constrained")
a, b, c, d, e, f = axes.flat

# (a) "Conversion rate" divided by impressions, which for Email are deliveries.
per_view = (channels["conversions"] / channels["impressions"] * 100).sort_values(
    ascending=False)
a.bar(per_view.index, per_view, color=BLUE)
a.set_title("(a) Email converts twice as well as Search", loc="left")
a.set_ylabel("Conversion rate (%)")

# (b) Titled as CPA, but each bar is the mean of the channel's weekly CPAs.
weekly = add_measures(weeks)
order = weekly.groupby("channel")["cpa"].mean().sort_values(ascending=False).index
sns.barplot(data=weekly, x="channel", y="cpa", estimator="mean", errorbar=None,
            order=order, color=BLUE, saturation=1, ax=b)  # fmt: skip
b.set_title("(b) Display is our most expensive channel", loc="left")
b.set(xlabel="", ylabel="Cost per acquisition (USD)")

# (c) Shares of spend among the channels someone listed; Affiliate was left out.
listed = channels.loc[["Search", "Display", "Social", "Email"], "spend"]
c.bar(listed.index, listed / listed.sum() * 100, color=BLUE)
c.set_title("(c) Search takes over a third of spend", loc="left")
c.set_ylabel("Share of spend (%)")

# (d) Two social campaigns that ran in different seasons, with different budgets.
social = weeks[weeks["campaign_id"].isin(["CMP03", "CMP09"])]
per_week = social.groupby("campaign_id")[["conversions", "spend"]].mean()
d.bar(["Spring Refresh", "Holiday Gift Guide"], per_week["conversions"],
      color=[BLUE, ORANGE])  # fmt: skip
d.set_title("(d) New creative lifted conversions 78%", loc="left")
d.set_ylabel("Conversions per week")

# (e) Two conversion rates on an axis that starts at 1.9 percent.
rates = channels.loc[["Search", "Email"], "conversion_rate"] * 100
e.bar(rates.index, rates, color=[BLUE, ORANGE])
e.set_ylim(1.9, 2.3)
e.set_title("(e) Email far outperforms Search", loc="left")
e.set_ylabel("Conversion rate (%)")

# (f) Weekly orders with the retargeting launch marked.
start = orders["order_date"] - pd.to_timedelta(orders["order_date"].dt.day_of_week,
                                               unit="D")  # fmt: skip
placed = orders.groupby(start).size().loc["2026-01-05":"2026-11-30"]
f.plot(placed.index, placed, color=BLUE)
f.axvline(pd.Timestamp("2026-06-01"), color=ORANGE, linestyle="--")
f.set_title("(f) Retargeting lifted weekly orders 13%", loc="left")
f.set_ylabel("Online orders per week")
f.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 3, 5, 7, 9, 11]))
f.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
for ax in axes.flat:
    ax.spines[["top", "right"]].set_visible(False)
fig.savefig("figures/polished_misleading.png", dpi=150)

# Read each panel back, then print what each title should have been based on.
def show(names, values, digits: int = 2) -> str:
    return ", ".join(f"{n} {float(v):.{digits}f}" for n, v in zip(names, values,
                                                                strict=True))


print("(a) drawn:  ", show(per_view.index, [p.get_height() for p in a.patches], 3))
print("    per click:", show(channels.index, channels["conversion_rate"] * 100))
print("(b) drawn:  ", show(order, [p.get_height() for p in b.patches]))
print("    pooled:   ", show(channels.index, channels["cpa"]))
print("(c) drawn:  ", show(listed.index, [p.get_height() for p in c.patches], 1))
print("    all five: ", show(channels.index, channels["spend"] / channels["spend"].sum()
                          * 100, 1))  # fmt: skip
print("(d) per week:", show(["CMP03", "CMP09"], per_week["conversions"]),
      "| spend", show(["CMP03", "CMP09"], per_week["spend"]))  # fmt: skip
cmp01 = weeks[weeks["campaign_id"] == "CMP01"].set_index("week_start")["conversions"]
print("    CMP01 in the same weeks:", show(["spring", "November"],
      [cmp01["2026-03-02":"2026-05-25"].mean(), cmp01["2026-11"].mean()]))  # fmt: skip
low, high = e.get_ylim()[0], [p.get_height() for p in e.patches]
seen = [h - low for h in high]
print(f"(e) visible {seen[0]:.2f} and {seen[1]:.2f} ({seen[1] / seen[0]:.1f} times) |"
      f" values {high[0]:.2f} and {high[1]:.2f} ({high[1] / high[0]:.2f} times)")
before, after = placed[:"2026-05-25"], placed["2026-06-01":]
june_to_october = placed["2026-06":"2026-10"].mean()
print(f"(f) before {before.mean():.1f} ({len(before)} weeks), after {after.mean():.1f}"
      f" ({len(after)} weeks), June to October {june_to_october:.1f}")

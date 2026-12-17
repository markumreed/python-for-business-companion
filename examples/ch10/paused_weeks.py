"""CMP04's paused weeks: absent rows, two denominators, and a line that hides a gap."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

weeks = pd.read_csv("data/clean/campaigns_clean.csv", parse_dates=["week_start"])
calendar = pd.Index(sorted(weeks["week_start"].unique()), name="week_start")

cmp04 = weeks[weeks["campaign_id"] == "CMP04"].set_index("week_start")
run = calendar[(calendar >= cmp04.index.min()) & (calendar <= cmp04.index.max())]
full = cmp04.reindex(run)  # one row per week of the run; absent weeks become NaN
absent = full.index[full["conversions"].isna()]
print("Weeks in the run:", len(run), "| weeks with a row:", len(cmp04))
print("No row:", [week.strftime("%b %d") for week in absent])

total = cmp04["conversions"].sum()
print(f"Conversions per week it ran: {total / len(cmp04):.2f}")
print(f"Conversions per week of its run: {total / len(run):.2f}")
print(f"Mean after filling the gap with 0: {full['conversions'].fillna(0).mean():.2f}")

fig, (left, right) = plt.subplots(1, 2, figsize=(8, 2.5), layout="constrained")
sns.lineplot(x=full.index, y=full["conversions"], errorbar=None, ax=left)
right.plot(full.index, full["conversions"])
for name, ax in (("seaborn lineplot", left), ("Matplotlib plot", right)):
    y = ax.lines[0].get_ydata()
    print(f"{name}: {len(y)} points, {pd.isna(y).sum()} missing")

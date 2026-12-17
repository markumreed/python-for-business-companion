"""A count plot counts rows: here, campaign-weeks, not campaigns."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

weeks = pd.read_csv("data/clean/campaigns_clean.csv")

fig, ax = plt.subplots(figsize=(6, 3), layout="constrained")
sns.countplot(data=weeks, y="channel", color="#257de0", ax=ax)
ax.set_xlabel("Campaign-weeks (rows), weeks starting Jan 5 to Nov 30, 2026")
fig.savefig("output/campaign_weeks_by_channel.png", dpi=150)

labels = [t.get_text() for t in ax.get_yticklabels()]
drawn = dict(zip(labels, [int(bar.get_width()) for bar in ax.patches], strict=True))
print("Bars:", drawn)
print("Rows:", weeks["channel"].value_counts(sort=False).to_dict())
print("Campaigns:", weeks.groupby("channel", sort=False)["campaign_id"].nunique()
      .to_dict())  # fmt: skip

"""What a seaborn bar plot draws when only the data and the axes are given."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

weeks = pd.read_csv("data/clean/campaigns_clean.csv")
by_channel = weeks.groupby("channel", sort=False)["conversions"]

fig, ax = plt.subplots()
sns.barplot(data=weeks, x="channel", y="conversions", ax=ax)  # defaults only
heights = [round(float(bar.get_height()), 2) for bar in ax.patches]
print("Default bar heights:", heights)
print("Mean per week:      ", by_channel.mean().round(2).tolist())
print("Error bars drawn:", len(ax.lines))
plt.close(fig)

fig, ax = plt.subplots()
sns.barplot(data=weeks, x="channel", y="conversions", estimator="sum",
            errorbar=None, ax=ax)  # fmt: skip
print("Stated bar heights: ", [round(bar.get_height()) for bar in ax.patches])
print("Total per channel:  ", by_channel.sum().tolist())
print("Error bars drawn:", len(ax.lines))
plt.close(fig)

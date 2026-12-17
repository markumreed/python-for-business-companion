"""Axes-level and figure-level seaborn functions return different objects."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

weeks = pd.read_csv("data/clean/campaigns_clean.csv")

ax = sns.barplot(data=weeks, x="conversions", y="channel", estimator="sum",
                 errorbar=None)  # fmt: skip
print("Axes-level function returns:", type(ax).__name__)
plt.close("all")

grid = sns.catplot(data=weeks, x="conversions", y="channel", col="channel",
                   kind="bar", estimator="sum", errorbar=None, height=2.5,
                   col_wrap=3, sharex=False)  # fmt: skip
print("Figure-level function returns:", type(grid).__name__)
print("Subplots in its figure:", len(grid.axes))
inches = [round(float(v), 1) for v in grid.figure.get_size_inches()]
print("Figure size in inches:", inches)
plt.close("all")

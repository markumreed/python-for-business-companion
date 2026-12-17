"""Weekly conversions by campaign as small multiples, on one shared scale."""

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

weeks = pd.read_csv("data/clean/campaigns_clean.csv", parse_dates=["week_start"])
weeks["campaign"] = weeks["campaign_id"] + " " + weeks["channel"]

# A missing combination stays NaN (Chapter 8), so a week with no row draws a gap.
wide = weeks.pivot_table(index="week_start", columns="campaign", values="conversions",
                         aggfunc="sum")  # fmt: skip
print("Cells:", wide.size, "| with a row:", wide.notna().sum().sum())
tidy = wide.reset_index().melt(id_vars="week_start", value_name="conversions")

g = sns.FacetGrid(tidy, col="campaign", col_wrap=5, height=1.7, aspect=1.25,
                  sharey=True)  # fmt: skip
g.map(plt.plot, "week_start", "conversions", color="#257de0", linewidth=1.5)
g.set_titles("{col_name}")
g.set_axis_labels("", "Per week")
for ax in g.axes.flat:
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 4, 7, 10]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
g.figure.suptitle("Weekly attributed conversions by campaign, 2026", x=0.01,
                  ha="left", y=1.04)  # fmt: skip
g.savefig("figures/campaign_small_multiples.png", dpi=150)
print(type(g).__name__, g.axes.shape, "| shared y-axis top:", g.axes[0].get_ylim()[1])

same = [np.array_equal(ax.lines[0].get_ydata(), wide[name].to_numpy(), equal_nan=True)
        for ax, name in zip(g.axes.flat, g.col_names, strict=True)]  # fmt: skip
print("Facets equal the table:", all(same))

loose = sns.FacetGrid(tidy, col="campaign", col_wrap=5, sharey=False)
loose.map(plt.plot, "week_start", "conversions")
tops = [f"{name[:5]} {round(ax.get_ylim()[1])}"
        for name, ax in zip(loose.col_names, loose.axes.flat, strict=True)]
print("Own tops, first row: ", ", ".join(tops[:5]))
print("Own tops, second row:", ", ".join(tops[5:]))

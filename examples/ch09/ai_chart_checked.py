"""What the assistant's chart drew, compared with the pooled rates."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from campaign_measures import summarize

df = pd.read_csv("data/clean/campaigns_clean.csv")
df["conversion_rate"] = df["conversions"] / df["clicks"] * 100

ax = sns.barplot(data=df, x="channel", y="conversion_rate")  # the assistant's call
drawn = pd.Series([bar.get_height() for bar in ax.patches],
                  index=[t.get_text() for t in ax.get_xticklabels()])  # fmt: skip
print("Error bars drawn:", len(ax.lines))
plt.close("all")

check = pd.DataFrame({
    "drawn": drawn,
    "mean_of_weeks": df.groupby("channel")["conversion_rate"].mean(),
    "pooled": summarize(df, "channel")["conversion_rate"] * 100,
})
check["gap_points"] = check["drawn"] - check["pooled"]
print(check.sort_values("pooled", ascending=False).round(3).to_string())
print("Ranked by the chart: ", list(check["drawn"].sort_values(ascending=False).index))
print("Ranked by the pooled:", list(check["pooled"].sort_values(ascending=False).index))

"""An assistant's channel chart, run as written."""

# Illustrative AI response (constructed for teaching). The prompt: "Make a bar chart
# comparing conversion rates by channel from campaigns_clean.csv."
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv("data/clean/campaigns_clean.csv")
df["conversion_rate"] = df["conversions"] / df["clicks"] * 100

plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="channel", y="conversion_rate")
plt.title("Conversion Rate by Channel")
plt.ylabel("Conversion Rate (%)")
plt.savefig("output/ai_conversion_rate.png")

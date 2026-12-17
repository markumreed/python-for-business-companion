# Illustrative AI response (constructed for teaching). The prompt: "Some daily totals
# in store_daily_revenue.csv are blank. Fill them in and give me each store's average
# daily net sales."
import pandas as pd

daily = pd.read_csv("data/small/store_daily_revenue.csv")
daily["net_sales"] = daily["net_sales"].fillna(0)  # missing revenue means no sales
average = daily.groupby("store_id")["net_sales"].mean().round(2)
print(average.to_string())

"""Center and spread of fulfillment time, overall and by supplier."""

import pandas as pd

from ops_data import delivered_shipments

pd.set_option("display.width", 88)
delivered = delivered_shipments()
days = delivered["fulfillment_days"]
print(f"Fulfillment days: mean {days.mean():.2f}, median {days.median():.0f},"
      f" standard deviation {days.std():.2f}")  # fmt: skip


def spread(d: pd.Series) -> pd.Series:
    q1, q3 = d.quantile(0.25), d.quantile(0.75)
    return pd.Series({"n": len(d), "mean": d.mean(), "median": d.median(),
                      "sd": d.std(), "q1": q1, "q3": q3, "iqr": q3 - q1,
                      "p90": d.quantile(0.9), "max": d.max()})  # fmt: skip


print(delivered.groupby("service_level")["fulfillment_days"].apply(spread)
      .unstack().round(2).to_string())  # fmt: skip
standard = delivered[delivered["service_level"] == "Standard"]
print("Standard shipments by supplier:")
print(standard.groupby("supplier_id")["fulfillment_days"].apply(spread)
      .unstack().round(2).to_string())  # fmt: skip

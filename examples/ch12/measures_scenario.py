"""Operations measures on a constructed week of picking data."""

import pandas as pd

# Constructed scenario (not HarborPoint's extracts, which record no picking errors or
# labor hours): one week of outbound picking at a distribution center.
week = pd.DataFrame({
    "day": ["Mon", "Tue", "Wed", "Thu", "Fri"],
    "orders": [410, 385, 402, 455, 120],
    "orders_with_error": [6, 4, 5, 9, 6],
    "lines": [1230, 1155, 1206, 1365, 360],
    "units": [1640, 1540, 1608, 1820, 480],
    "labor_hours": [96, 92, 94, 104, 40],
    "handling_cost": [2880.0, 2760.0, 2820.0, 3120.0, 1200.0],
})
total = week.drop(columns="day").sum()
print(f"Throughput: {total['orders']:.0f} orders in 5 days,"
      f" {total['orders'] / 5:.1f} per day")  # fmt: skip
defects = total["orders_with_error"] / total["orders"]
print(f"Order accuracy: {1 - defects:.4f} | defect rate: {defects:.4f}")
hours = total["labor_hours"]
print(f"Productivity: {total['lines'] / hours:.2f} lines per labor hour")
print(f"Handling cost per unit: ${total['handling_cost'] / total['units']:.2f}")
daily = week["orders_with_error"] / week["orders"]
print(f"Mean of the daily defect rates: {daily.mean():.4f}"
      f" (Friday: {daily.iloc[4]:.3f})")  # fmt: skip

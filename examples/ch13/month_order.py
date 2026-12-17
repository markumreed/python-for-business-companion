"""Text sorts letter by letter: month labels need dates to sort in time order."""

import pandas as pd

iso = ["2026-11", "2026-07", "2026-09", "2026-10", "2026-08"]
abbreviated = ["Nov-2026", "Jul-2026", "Sep-2026", "Oct-2026", "Aug-2026"]
print("ISO text, sorted:   ", sorted(iso))
print("Month-year, sorted: ", sorted(abbreviated))

# Parsed with an explicit format, they sort as dates.
months = pd.to_datetime(pd.Series(abbreviated), format="%b-%Y")
print("Parsed, sorted:     ", months.sort_values().dt.strftime("%b-%Y").tolist())

# Grouping by a month NAME sorts the names alphabetically.
sales = pd.DataFrame({"month": months, "revenue": [63.0, 27.0, 45.0, 54.0, 36.0]})
by_name = sales.groupby(sales["month"].dt.strftime("%b"))["revenue"].sum()
print("Grouped by name:", by_name.to_dict())
# Grouping by the period keeps time order; the label can be formatted afterward.
by_period = sales.groupby(sales["month"].dt.to_period("M"))["revenue"].sum()
print("Grouped by period:", by_period.index.astype(str).tolist())
print("In time order:", by_period.index.is_monotonic_increasing)

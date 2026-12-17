"""Time zones and daylight saving time, with constructed timestamps.

HarborPoint's extracts record dates without times of day, so nothing in them depends on
a time zone. These timestamps are constructed to show what to check when a file does.
"""

import datetime as dt
from zoneinfo import ZoneInfo

utc = ZoneInfo("UTC")
eastern = ZoneInfo("America/New_York")
pacific = ZoneInfo("America/Los_Angeles")

# An aware timestamp names its zone, so it is one moment wherever it is read.
order = dt.datetime(2026, 11, 30, 23, 40, tzinfo=pacific)
print("Placed in Los Angeles:", order)
print("Same moment, UTC:     ", order.astimezone(utc))
print("Same moment, New York:", order.astimezone(eastern))
print("Month by local date:", order.strftime("%Y-%m"),
      "| by UTC date:", order.astimezone(utc).strftime("%Y-%m"))  # fmt: skip

# A naive timestamp has no zone; Python refuses to compare it with an aware one.
naive = dt.datetime(2026, 11, 30, 23, 40)
try:
    print(naive < order)
except TypeError as error:
    print("TypeError:", error)

# Days that daylight saving time changes are not 24 hours long in local time.
for day in [dt.date(2026, 3, 8), dt.date(2026, 11, 1), dt.date(2026, 11, 2)]:
    start = dt.datetime.combine(day, dt.time(0), tzinfo=eastern)
    end = dt.datetime.combine(day + dt.timedelta(days=1), dt.time(0), tzinfo=eastern)
    hours = (end.astimezone(utc) - start.astimezone(utc)) / dt.timedelta(hours=1)
    print(f"{day:%a %b %d, %Y} in New York lasted {hours:.0f} hours")

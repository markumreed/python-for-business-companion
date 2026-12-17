"""Dates with Python's datetime module: build, read, write, and subtract them."""

import datetime as dt

# A date is a calendar day; a datetime adds a time of day.
extract_run = dt.date(2026, 12, 11)
print("Extract run:", extract_run, "|", extract_run.strftime("%A, %B %d, %Y"))
last_day = extract_run - dt.timedelta(days=1)  # the last day the extract covers
print("Last day covered:", last_day)

# Read text into dates: one format code for each part of the text.
opened = dt.date.fromisoformat("2026-08-15")  # Canyon Gate's opening day
settlement = dt.datetime.strptime("Jul-2026", "%b-%Y")
print("Parsed:", opened, "|", settlement, "|", type(settlement).__name__)

# Subtracting two dates gives a timedelta; .days is its length in whole days.
open_span = last_day - opened
print("Canyon Gate:", open_span.days, "days after opening to December 10;",
      open_span.days + 1, "calendar days counting both")  # fmt: skip

# December 2026 in the extract: the days covered out of the days in the month.
first = dt.date(2026, 12, 1)
next_month = dt.date(2027, 1, 1)
print("December covered:", (last_day - first).days + 1, "of",
      (next_month - first).days, "days")  # fmt: skip

# Dates compare in time order, and the weekday comes from the date itself.
print("Thanksgiving:", dt.date(2026, 11, 26).strftime("%a"),
      "| before the extract ran:", dt.date(2026, 11, 26) < extract_run)  # fmt: skip

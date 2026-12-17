"""Appendix I (optional): JSON, Unix timestamps, and time zones."""

import json
import os

import pandas as pd

# JSON: write a dictionary of results, then read it back
os.makedirs("output", exist_ok=True)
results = {"store": "S02", "net_sales": 1234.5, "months": ["2026-01", "2026-02"]}
with open("output/results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=2)
with open("output/results.json", encoding="utf-8") as file:
    print(json.load(file) == results)

# Unix timestamps count seconds since 1970-01-01 00:00 UTC
stamps = pd.Series([1767225600, 1767268800])
utc = pd.to_datetime(stamps, unit="s", utc=True)
print(utc.dt.strftime("%Y-%m-%d %H:%M %Z").tolist())

# Time zones: attach a zone to naive times, then convert
naive = pd.Series(pd.to_datetime(["2026-03-07 23:30", "2026-03-08 23:30"]))
eastern = naive.dt.tz_localize("America/New_York")
print(eastern.dt.tz_convert("UTC").dt.strftime("%m-%d %H:%M").tolist())

# Daylight saving time: 2:30 a.m. did not exist on March 8, 2026, in New York
gap = pd.Series(pd.to_datetime(["2026-03-08 02:30"]))
try:
    gap.dt.tz_localize("America/New_York")
except Exception as error:
    print(type(error).__name__)
print(gap.dt.tz_localize("America/New_York", nonexistent="shift_forward").tolist())

# More date operations: weekday names, ISO weeks, and month ends
days = pd.Series(pd.to_datetime(["2026-11-26", "2026-12-10"]))
print(days.dt.day_name().tolist(), days.dt.isocalendar()["week"].tolist())
print((days + pd.offsets.MonthEnd(0)).dt.strftime("%Y-%m-%d").tolist())

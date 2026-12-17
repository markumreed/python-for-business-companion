"""The weekly supplier scorecard rebuilt on the shared, tested functions."""

from harborpoint_metrics import format_rate, on_time_rate
from scorecard_counts import week_counts

counts = week_counts("2026-03-23", "2026-03-29", report_date="2026-03-30")
measured = {}
week = [0, 0, 0, 0]  # shipments, delivered, on time, overdue
for key in sorted(counts):
    supplier, level = key
    shipments, delivered, on_time, overdue = counts[key]
    for i in range(4):
        week[i] += counts[key][i]
    rate = on_time_rate(on_time, delivered)
    shown = format_rate(rate)
    line = f"{supplier} {level:<8} {on_time:>2} of {delivered:>2} {shown:>7}"
    if overdue > 0:
        line += f"  {overdue} overdue"
    if rate is None:
        line += " (no deliveries recorded)"
    else:
        measured[key] = rate
    print(line)

lowest = min(measured, key=lambda key: measured[key])
print("Lowest measured rate:", lowest[0], lowest[1], format_rate(measured[lowest]))
week_rate = format_rate(on_time_rate(week[2], week[1]))
print("Week:", week[2], "of", week[1], "on time", week_rate, "|", week[3], "overdue")

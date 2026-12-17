"""Operations' weekly supplier scorecard as it ran on March 30, 2026, before any fix."""

from scorecard_counts import week_counts


def on_time_rate(on_time, delivered):
    return on_time / delivered


counts = week_counts("2026-03-23", "2026-03-29", report_date="2026-03-30")
for key in sorted(counts):
    supplier, level = key
    shipments, delivered, on_time, overdue = counts[key]
    print(supplier, level, f"{on_time_rate(on_time, delivered):.1%}")

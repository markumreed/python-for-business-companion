"""The same scorecard after a team member applied an AI assistant's suggested fix.

Illustrative AI response (constructed for teaching): the on_time_rate function below
is the assistant's suggestion, pasted in unchanged.
"""

from scorecard_counts import week_counts


def on_time_rate(on_time, delivered):
    try:
        return on_time / delivered
    except ZeroDivisionError:
        return 0.0  # avoid division by zero


counts = week_counts("2026-03-23", "2026-03-29", report_date="2026-03-30")
rates = {}
for key in sorted(counts):
    supplier, level = key
    shipments, delivered, on_time, overdue = counts[key]
    rates[key] = on_time_rate(on_time, delivered)
    print(supplier, level, f"{rates[key]:.1%}")
lowest = min(rates, key=lambda key: rates[key])
print("Lowest on-time rate:", lowest[0], lowest[1], f"{rates[lowest]:.1%}")

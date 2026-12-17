# The same week's on-time rate, as known on two different mornings.
from harborpoint_metrics import format_rate, on_time_rate
from scorecard_counts import week_counts

for report_date in ["2026-03-30", "2026-04-06"]:
    counts = week_counts("2026-03-23", "2026-03-29", report_date)
    delivered, on_time, overdue = 0, 0, 0
    for key in counts:
        delivered += counts[key][1]
        on_time += counts[key][2]
        overdue += counts[key][3]
    rate = format_rate(on_time_rate(on_time, delivered))
    print(report_date, on_time, "of", delivered, "on time", rate, "| overdue:", overdue)

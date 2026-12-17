"""Count shipments by supplier and service level for a weekly scorecard (Chapter 4)."""

import csv

from harborpoint_metrics import shipment_status


def week_counts(first, last, report_date):
    """Return {(supplier_id, service_level): [shipments, delivered, on_time, overdue]}.

    Counts shipments promised from first to last (YYYY-MM-DD text, inclusive). A
    delivery counts only if it was recorded before report_date, as the scorecard
    would have seen it on the morning of the report.
    """
    service = {}
    with open("data/synthetic/orders.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            service[row["order_id"]] = row["service_level"]
    counts = {}
    with open("data/synthetic/shipments.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if not first <= row["promised_date"] <= last:
                continue
            delivered = row["delivered_date"]
            if delivered == "" or delivered >= report_date:
                delivered = None  # not yet recorded on the morning of the report
            status = shipment_status(row["promised_date"], delivered, report_date)
            key = (row["supplier_id"], service[row["order_id"]])
            if key not in counts:
                counts[key] = [0, 0, 0, 0]
            counts[key][0] += 1
            if status == "on time" or status == "late":
                counts[key][1] += 1
            if status == "on time":
                counts[key][2] += 1
            if status == "overdue":
                counts[key][3] += 1
    return counts

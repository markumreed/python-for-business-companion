# Online shipments as fulfillment saw them on the morning of Monday, March 23, 2026.
# Deliveries through March 22 had been recorded; None means none recorded yet.
report_date = "2026-03-23"
shipments = [
    {"shipment_id": "SH001573", "promised": "2026-03-18", "delivered": "2026-03-22"},
    {"shipment_id": "SH001579", "promised": "2026-03-18", "delivered": "2026-03-19"},
    {"shipment_id": "SH001587", "promised": "2026-03-21", "delivered": "2026-03-20"},
    {"shipment_id": "SH001588", "promised": "2026-03-21", "delivered": None},
    {"shipment_id": "SH001593", "promised": "2026-03-22", "delivered": "2026-03-22"},
    {"shipment_id": "SH001620", "promised": "2026-03-23", "delivered": None},
    {"shipment_id": "SH001630", "promised": "2026-03-20", "delivered": None},
    {"shipment_id": "SH001631", "promised": "2026-03-20", "delivered": "2026-03-20"},
]

counts = {"on time": 0, "late": 0, "overdue": 0, "in transit": 0}
for s in shipments:
    if s["delivered"] is not None:
        if s["delivered"] <= s["promised"]:
            status = "on time"
        else:
            status = "late"
    elif s["promised"] < report_date:
        status = "overdue"
    else:
        status = "in transit"
    counts[status] += 1
    print(s["shipment_id"], s["promised"], s["delivered"], status)
print(counts)

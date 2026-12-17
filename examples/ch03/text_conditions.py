# Two conditions that treat text from a file as if it were something else.
returned = "False"  # the CSV's returned column holds text
if returned:
    print("Line skipped as a return")  # runs: any non-empty text counts as true

# In a file, a shipment not yet delivered has an empty delivered date: "".
shipment = {"shipment_id": "SH001620", "promised_date": "2026-03-23",
            "delivered_date": ""}  # fmt: skip
if shipment["delivered_date"] > shipment["promised_date"]:
    print(shipment["shipment_id"], "late")
else:
    print(shipment["shipment_id"], "on time")  # wrong: it has not arrived

"""Is lateness made in the supplier's warehouse or on the road?"""

from ops_data import delivered_shipments

delivered = delivered_shipments()
delivered["result"] = delivered["on_time"].map({True: "on time", False: "late"})

# Where does the time go? Processing (order to ship) and transit (ship to delivery).
stages = delivered.groupby("result")[["processing_days", "transit_days"]].mean()
print(stages.round(2).to_string())
late = delivered[~delivered["on_time"]]
days_late = (late["delivered_date"] - late["promised_date"]).dt.days
print(f"Late shipments: {len(late)}, days late: median {days_late.median():.0f},"
      f" from {days_late.min()} to {days_late.max()}")  # fmt: skip
print("Shipped after the promised date:",
      int((late["ship_date"] > late["promised_date"]).sum()))  # fmt: skip
by_supplier = delivered.groupby(["supplier_id", "result"])[
    ["processing_days", "transit_days"]].mean().unstack()  # fmt: skip
print(by_supplier.round(2).to_string())

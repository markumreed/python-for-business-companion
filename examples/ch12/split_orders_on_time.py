"""Do orders with more shipments arrive complete and on time less often?"""

import matplotlib.pyplot as plt
import seaborn as sns

from ops_data import load_shipments

shipments = load_shipments()
shipments["on_time"] = shipments["delivered_date"] <= shipments["promised_date"]
per_order = shipments.groupby("order_id").agg(
    shipments=("shipment_id", "count"), service_level=("service_level", "first"),
    delivered=("delivered_date", "count"), on_time=("on_time", "all"))  # fmt: skip
# An order is judged only when every one of its shipments has arrived.
done = per_order[per_order["delivered"] == per_order["shipments"]]
print("Delivered orders:", len(done), "| every shipment on time:",
      f"{done['on_time'].mean():.4f}")  # fmt: skip
table = done.groupby(["service_level", "shipments"])["on_time"].agg(
    orders="size", rate="mean").reset_index()  # fmt: skip
wide = table.pivot(index="shipments", columns="service_level")
wide.columns = [f"{level} {name}" for name, level in wide.columns]
print(wide.round(3).to_string())

# Orders with five shipments are too few to plot as a rate.
plot = table[table["shipments"] <= 4].assign(percent=lambda t: t["rate"] * 100)
grid = sns.relplot(data=plot, x="shipments", y="percent", col="service_level",
                   col_order=["Standard", "Priority"], kind="line", marker="o",
                   errorbar=None, height=3.4, aspect=1.1)  # fmt: skip
grid.set_axis_labels("Shipments in the order", "Orders fully on time (%)")
grid.set_titles("{col_name} orders")
grid.set(xticks=[1, 2, 3, 4], ylim=(0, 100))
grid.figure.suptitle("The more shipments an order needs, the less often all arrive "
                     "on time", y=1.03)  # fmt: skip
grid.savefig("figures/split_orders.png", dpi=150)
plt.close("all")
print("Priority share by shipments:",
      done.groupby("shipments")["service_level"]
      .apply(lambda s: round((s == "Priority").mean(), 3)).to_dict())  # fmt: skip

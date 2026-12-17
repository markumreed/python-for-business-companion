"""Chapter 12's shared loading: the repaired shipments with their orders' details."""

import pandas as pd

DATES = ["ship_date", "promised_date", "delivered_date"]


def load_shipments(folder: str = "data") -> pd.DataFrame:
    """One row per shipment, with its order's date and service level and three spans."""
    shipments = pd.read_csv(folder + "/clean/shipments_clean.csv", parse_dates=DATES)
    orders = pd.read_csv(folder + "/synthetic/orders.csv", parse_dates=["order_date"])
    table = shipments.merge(orders, on="order_id", how="left",
                            validate="many_to_one", indicator=True)  # fmt: skip
    assert (table["_merge"] == "both").all(), "a shipment without its order"
    table = table.drop(columns="_merge")
    # Subtracting two dates gives a time span; .dt.days turns it into whole days.
    table["processing_days"] = (table["ship_date"] - table["order_date"]).dt.days
    table["transit_days"] = (table["delivered_date"] - table["ship_date"]).dt.days
    table["fulfillment_days"] = (table["delivered_date"] - table["order_date"]).dt.days
    return table


def delivered_shipments(folder: str = "data") -> pd.DataFrame:
    """Delivered shipments with on_time; in transit is neither late nor on time."""
    table = load_shipments(folder)
    delivered = table[table["delivered_date"].notna()].copy()
    delivered["on_time"] = delivered["delivered_date"] <= delivered["promised_date"]
    return delivered


def rate_table(delivered: pd.DataFrame, by) -> pd.DataFrame:
    """On-time shipments, delivered shipments, and their ratio for each group."""
    table = delivered.groupby(by).agg(on_time=("on_time", "sum"),
                                      delivered=("on_time", "size"))  # fmt: skip
    table["rate"] = table["on_time"] / table["delivered"]
    return table

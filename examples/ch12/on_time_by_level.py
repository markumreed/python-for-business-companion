"""On-time rates within each service level, beside the overall rate."""

from ops_data import delivered_shipments, rate_table

delivered = delivered_shipments()
by_level = rate_table(delivered, ["supplier_id", "service_level"])
rates = by_level["rate"].unstack()
rates["overall"] = rate_table(delivered, "supplier_id")["rate"]
counts = by_level["delivered"].unstack()
rates["priority_share"] = counts["Priority"] / counts.sum(axis=1)
print(rates.round(4).to_string())

# Rank 1 is the highest rate in each column.
ranks = rates[["Priority", "Standard", "overall"]].rank(ascending=False).astype(int)
print(ranks.T.to_string())
print("Company:", rate_table(delivered, "service_level")["rate"].round(4).to_dict())

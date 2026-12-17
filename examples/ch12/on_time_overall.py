"""The draft scorecard: each supplier's on-time rate over all its shipments."""

from ops_data import delivered_shipments, rate_table

delivered = delivered_shipments()
scorecard = rate_table(delivered, "supplier_id").sort_values("rate", ascending=False)
scorecard["rank"] = range(1, len(scorecard) + 1)
print(scorecard.round(4).to_string())
print("All suppliers:", int(scorecard["on_time"].sum()), "of",
      int(scorecard["delivered"].sum()),
      f"= {scorecard['on_time'].sum() / scorecard['delivered'].sum():.4f}")  # fmt: skip

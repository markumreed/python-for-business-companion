"""Slicing into many subgroups: where do the extreme rates come from?"""

from ops_data import delivered_shipments, rate_table

delivered = delivered_shipments()
delivered["month"] = delivered["order_date"].dt.month
groups = rate_table(delivered, ["supplier_id", "service_level", "month"])
print("Subgroups:", len(groups), "| shipments per subgroup from",
      groups["delivered"].min(), "to", groups["delivered"].max())  # fmt: skip
print("The five lowest rates:")
print(groups.sort_values("rate").head(5).round(3).to_string())
for label, part in [("fewer than 30", groups[groups["delivered"] < 30]),
                    ("100 or more", groups[groups["delivered"] >= 100])]:
    print(f"Subgroups with {label} shipments: {len(part)}, rates from"
          f" {part['rate'].min():.3f} to {part['rate'].max():.3f}")  # fmt: skip

"""Totals of a subset, side by side with the whole: conditional aggregation."""

from sales_lines import sales_lines

lines = sales_lines()
lines["member_net"] = lines["net_sales"].where(lines["customer_id"].notna(), 0.0)
lines["discounted_net"] = lines["net_sales"].where(lines["discount_amount"] > 0, 0.0)
channel = lines.groupby("channel")[["net_sales", "member_net", "discounted_net"]].sum()
channel["member_share"] = channel["member_net"] / channel["net_sales"]
channel["discounted_share"] = channel["discounted_net"] / channel["net_sales"]
print(channel.round(3).to_string())

november = lines[(lines["store_id"] == "S01")
                 & lines["transaction_date"].str.startswith("2026-11")]  # fmt: skip
bulk = november.loc[november["flag_bulk_order"], "net_sales"].sum()
print()
print(f"Harbor Square, November: ${november['net_sales'].sum():,.2f}, of which the "
      f"flagged bulk order ${bulk:,.2f}")  # fmt: skip

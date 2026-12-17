"""A mean of rates is not the rate of the whole."""

from ops_data import delivered_shipments, rate_table

delivered = delivered_shipments()
levels = rate_table(delivered, "service_level")
print(levels.round(4).to_string())
print(f"Mean of the two rates: {levels['rate'].mean():.4f}")
print(f"Pooled rate: {levels['on_time'].sum() / levels['delivered'].sum():.4f}")
suppliers = rate_table(delivered, "supplier_id")
print(f"Mean of the eight suppliers' rates: {suppliers['rate'].mean():.4f}")

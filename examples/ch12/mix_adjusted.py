"""An overall rate is a weighted average; compare suppliers with one weighting."""

from ops_data import delivered_shipments, rate_table

delivered = delivered_shipments()
rates = rate_table(delivered, ["supplier_id", "service_level"])["rate"].unstack()
counts = rate_table(delivered, ["supplier_id", "service_level"])["delivered"].unstack()

# A supplier's overall rate is its two rates weighted by its own mix of shipments.
own_mix = counts.div(counts.sum(axis=1), axis=0)
weighted = (rates * own_mix).sum(axis=1)
overall = rate_table(delivered, "supplier_id")["rate"]
print("Own-mix weighted rate equals the overall rate:",
      bool(((weighted - overall).abs() < 1e-12).all()))  # fmt: skip

# Weight every supplier's rates by the same mix: the company's.
company = counts.sum() / counts.sum().sum()
print("Company mix:", company.round(4).to_dict())
adjusted = (rates * company).sum(axis=1)
table = rates.assign(overall=overall, company_mix=adjusted)
table = table.sort_values("company_mix", ascending=False)
print(table.round(4).to_string())

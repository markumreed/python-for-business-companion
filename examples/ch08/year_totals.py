"""The year's sales measures, each from its definition in the data dictionary."""

from sales_lines import sales_lines

lines = sales_lines()
net_sales = lines["net_sales"].sum()
gross_profit = lines["gross_profit"].sum()  # missing for P058's kept lines: skipped
costed = lines["costed_net_sales"].sum()  # the margin's denominator: same lines

print(f"Lines:                 {len(lines):,}")
print(f"Transactions:          {lines['transaction_id'].nunique():,}")
print(f"Units sold:            {lines.loc[~lines['returned'], 'quantity'].sum():,}")
print(f"Net sales:             ${net_sales:,.2f}")
print(f"Gross profit:          ${gross_profit:,.2f} (lines with a known cost)")
print(f"Gross margin:          {gross_profit / costed:.1%} (ratio of the two sums)")
print(f"Net sales without cost data (P058): ${net_sales - costed:,.2f}")

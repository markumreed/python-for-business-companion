"""An average per line is not an average per transaction."""

from sales_lines import sales_lines

lines = sales_lines()
per_line = lines["net_sales"].mean()  # net sales / lines
per_transaction = lines.groupby("transaction_id")["net_sales"].sum()  # one per receipt
atv = per_transaction.mean()  # net sales / transactions
basket = lines.groupby("transaction_id").size()  # lines on each receipt

print(f"Average net sales per line:  ${per_line:,.2f}")
print(f"Average transaction value:   ${atv:,.2f}")
print(f"Average lines per transaction: {basket.mean():.4f}")
print(f"Per line x lines per transaction: ${per_line * basket.mean():,.2f}")
print()
print("Lines per transaction (count of transactions)")
print(basket.value_counts().sort_index().to_string())
print(f"Median transaction value: ${per_transaction.median():,.2f}")

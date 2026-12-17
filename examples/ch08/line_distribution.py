"""What a typical sales line looks like: center, spread, and shape."""

from sales_lines import sales_lines

lines = sales_lines()
sold = lines.loc[~lines["returned"], "net_sales"]  # the lines HarborPoint kept

print("Net sales per kept line (USD)")
print(sold.describe().round(2).to_string())
print()
print("Percentiles:", sold.quantile([0.1, 0.5, 0.9]).round(2).to_dict())
print(f"Interquartile range: {sold.quantile(0.75) - sold.quantile(0.25):.2f}")
print(f"Range: {sold.max() - sold.min():.2f}")
print(f"Mean minus median: {sold.mean() - sold.median():.2f}")
print(f"Lines above the mean: {(sold > sold.mean()).mean():.1%}")

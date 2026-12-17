# The five Riverside transactions of March 1-3, 2026, one entry per transaction.
# Each value is that transaction's lines: quantity * unit price - discount.
net_sales = {
    "T0002457": 1 * 119.00 + 1 * 22.00,
    "T0002458": 1 * 24.00 + 1 * 45.00 + 1 * 119.00,
    "T0002460": 1 * 34.00 + 1 * 44.00 + 1 * 29.00,
    "T0002504": 3 * 22.00 - 6.60 + 1 * 119.00,
    "T0002537": 1 * 149.00 + 1 * 36.00 + 1 * 89.00 + 1 * 49.00,
}
# Each value is that transaction's lines: quantity * unit cost.
cost = {
    "T0002457": 1 * 84.00 + 1 * 6.80,
    "T0002458": 1 * 8.10 + 1 * 14.80 + 1 * 84.00,
    "T0002460": 1 * 12.90 + 1 * 14.20 + 1 * 7.90,
    "T0002504": 3 * 6.80 + 1 * 46.00,
    "T0002537": 1 * 52.00 + 1 * 17.50 + 1 * 38.00 + 1 * 33.00,
}

total_net_sales = sum(net_sales.values())
total_cost = sum(cost.values())
gross_profit = total_net_sales - total_cost

print("Transactions:", len(net_sales))
print("Net sales:", total_net_sales)
print("Cost:", total_cost)
print("Gross profit:", gross_profit)
print("Gross profit is 497.80:", gross_profit == 497.80)
print(f"Gross profit, displayed to the cent: ${gross_profit:.2f}")
print(f"Gross margin: {gross_profit / total_net_sales:.1%}")
print(f"Average transaction value: ${total_net_sales / len(net_sales):.2f}")

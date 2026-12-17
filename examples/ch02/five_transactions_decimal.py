# The same five transactions with exact decimal arithmetic.
# Decimal values are built from text, so "6.60" means exactly 6.60.
from decimal import Decimal

net_sales = {
    "T0002457": 1 * Decimal("119.00") + 1 * Decimal("22.00"),
    "T0002458": 1 * Decimal("24.00") + 1 * Decimal("45.00") + 1 * Decimal("119.00"),
    "T0002460": 1 * Decimal("34.00") + 1 * Decimal("44.00") + 1 * Decimal("29.00"),
    "T0002504": 3 * Decimal("22.00") - Decimal("6.60") + 1 * Decimal("119.00"),
    "T0002537": 1 * Decimal("149.00") + 1 * Decimal("36.00") + 1 * Decimal("89.00")
    + 1 * Decimal("49.00"),
}  # fmt: skip
cost = {
    "T0002457": 1 * Decimal("84.00") + 1 * Decimal("6.80"),
    "T0002458": 1 * Decimal("8.10") + 1 * Decimal("14.80") + 1 * Decimal("84.00"),
    "T0002460": 1 * Decimal("12.90") + 1 * Decimal("14.20") + 1 * Decimal("7.90"),
    "T0002504": 3 * Decimal("6.80") + 1 * Decimal("46.00"),
    "T0002537": 1 * Decimal("52.00") + 1 * Decimal("17.50") + 1 * Decimal("38.00")
    + 1 * Decimal("33.00"),
}  # fmt: skip

gross_profit = sum(net_sales.values()) - sum(cost.values())
print("Net sales:", sum(net_sales.values()))
print("Cost:", sum(cost.values()))
print("Gross profit:", gross_profit)
print("Gross profit is 497.80:", gross_profit == Decimal("497.80"))
print("From a float:", Decimal(6.60))

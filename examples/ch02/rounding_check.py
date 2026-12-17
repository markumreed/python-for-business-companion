# Checking an explanation of round() with known inputs before relying on it.
from decimal import ROUND_HALF_UP, Decimal

print(round(1.125, 2))  # a discount of $2.25 split over two units
print(Decimal(1.125))  # the exact value Python stored for 1.125
print(round(0.5), round(1.5), round(2.5))  # more ties: halfway between two choices

# HarborPoint's register rule: to the nearest cent, half a cent rounded up.
per_unit = Decimal("2.25") / 2
print(per_unit, per_unit.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))

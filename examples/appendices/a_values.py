"""Appendix A: values, types, operators, and collections at a glance."""

from decimal import ROUND_HALF_UP, Decimal

# Types and conversions
print(int.__name__, float.__name__, str.__name__, bool.__name__)
print(int("42"), float("19.99"), int(19.99), str(5) + " units")

# Arithmetic: / always gives a float; // and % give the quotient and remainder
print(7 / 2, 7 // 2, 7 % 2, 2**3)

# Rounding: round() goes to the even choice on exact ties; Decimal can round half up
print(round(2.5), round(3.5), round(0.125, 2))
print(Decimal("0.125").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
print(0.1 + 0.2 == 0.3, Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))

# Formatting
print(f"{1234.5:,.2f} | {0.4567:.1%} | {42:>6}|")

# Comparisons and Boolean logic
quantity = 12
print(0 < quantity <= 10, quantity > 10 and quantity < 20, not quantity)

# Strings
print(" kitchen ".strip().title(), ["S01", "S02", "S03"], "P058"[1:], len("P058"))

# Collections
stores = ["S01", "S02"]
stores.append("S03")
prices = {"P001": 64.0, "P002": 24.0}
seen = {"S01", "S02", "S03"}
opened = ("S08", "2026-08-15")
store, date = opened  # tuple unpacking
print(stores, prices.get("P003", "no price"), sorted(seen - {"S02"}), store, date)
print(sorted(prices.items(), key=lambda item: item[1]))

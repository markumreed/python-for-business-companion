"""Appendix A: functions, exceptions, and reading and writing a small file."""

import csv
import os


def line_net_sales(quantity: int, unit_price: float, discount: float = 0.0) -> float:
    """Return a line's net sales; refuse a negative quantity."""
    if quantity < 0:
        raise ValueError(f"quantity cannot be negative: {quantity}")
    return round(quantity * unit_price - discount, 2)


print(line_net_sales(2, 19.99), line_net_sales(2, 19.99, discount=4.0))
try:
    line_net_sales(-1, 19.99)
except ValueError as error:
    print("Refused:", error)

os.makedirs("output", exist_ok=True)
rows = [{"line": "L1", "net": "39.98"}, {"line": "L2", "net": "35.98"}]
with open("output/lines.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["line", "net"])
    writer.writeheader()
    writer.writerows(rows)

with open("output/lines.csv", newline="", encoding="utf-8") as file:
    total = sum(float(row["net"]) for row in csv.DictReader(file))
print("Total from the file:", round(total, 2))

try:
    with open("output/missing.csv", encoding="utf-8") as file:
        file.read()
except FileNotFoundError as error:
    print("Not found:", error.filename)

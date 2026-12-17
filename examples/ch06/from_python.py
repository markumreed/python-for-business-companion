"""Two ways to build a DataFrame from Python data: a list of dictionaries (one per
record) and a dictionary of lists (one per column). The records are transaction
T0002504 at Riverside, March 2, 2026, from Chapter 2's audit."""

import pandas as pd

# One dictionary per transaction line, the shape of the records in Chapter 2.
records = [
    {"line_id": "L0005768", "product_name": "Utensil Set (6)", "quantity": 3,
     "unit_price": 22.00, "discount_amount": 6.60},
    {"line_id": "L0005769", "product_name": "Weighted Blanket 15 lb", "quantity": 1,
     "unit_price": 119.00, "discount_amount": 0.00},
]  # fmt: skip
lines = pd.DataFrame(records)
print(lines)
print("Shape:", lines.shape)  # (rows, columns)

# One list per column: the same table, built column by column.
columns = {
    "line_id": ["L0005768", "L0005769"],
    "product_name": ["Utensil Set (6)", "Weighted Blanket 15 lb"],
    "quantity": [3, 1],
    "unit_price": [22.00, 119.00],
    "discount_amount": [6.60, 0.00],
}
print("Same table:", lines.equals(pd.DataFrame(columns)))

# One column is a Series: values, each with a label from the index.
quantity = lines["quantity"]
print(type(quantity).__name__, "| labels:", quantity.index.tolist(),
      "| values:", quantity.tolist())  # fmt: skip
print(lines.dtypes)

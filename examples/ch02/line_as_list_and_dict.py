# Line L0005768 represented two ways.
line_as_list = ["L0005768", "T0002504", "P008", "Utensil Set (6)", 3, 22.00, 6.60]
line_as_dict = {
    "line_id": "L0005768",
    "transaction_id": "T0002504",
    "product_id": "P008",
    "product": "Utensil Set (6)",
    "quantity": 3,
    "unit_price": 22.00,
    "discount": 6.60,
}

# The same calculation: positions versus names.
print(line_as_list[4] * line_as_list[5] - line_as_list[6])
print(line_as_dict["quantity"] * line_as_dict["unit_price"] - line_as_dict["discount"])

# Adding and updating entries in the dictionary.
line_as_dict["unit_cost"] = 6.80  # a new key
line_as_dict["discount"] = 6.60  # an existing key: the value is replaced
print(len(line_as_list), len(line_as_dict))
print(line_as_dict.get("returned"), line_as_dict.get("returned", False))

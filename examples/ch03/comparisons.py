# Comparisons produce True or False. Business rules are built from them.
spend = 100.00
print(spend > 100, spend >= 100, spend == 100, spend != 100)

on_hand = 10
reorder_point = 10
print(on_hand < reorder_point, on_hand <= reorder_point)

# Combining conditions: and, or, not. Test for None with `is`, not ==.
customer_id = "C02251"
is_member = customer_id is not None
print(is_member and spend >= 100, is_member or spend >= 100, not is_member)

# Membership: is a value in a collection, or is some text inside other text?
promoted = ["P005", "P043", "P047"]
print("P043" in promoted, "P013" in promoted, "Mug" in "Ceramic Mug Set (4)")

# A chained comparison: is a date inside a week? (These dates compare as text.)
date = "2026-03-21"
print("2026-03-16" <= date <= "2026-03-22")

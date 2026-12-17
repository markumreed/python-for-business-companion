# Units on hand for the 12 Bedding & Bath products at DC-EAST, March 16, 2026.
on_hand = [61, 37, 54, 28, 13, 29, 10, 1, 9, 0, 9, 7]

total = 0
for units in on_hand:
    total += units
print("Loop total:", total, "| sum():", sum(on_hand))
print("Products:", len(on_hand), "| average:", round(total / len(on_hand), 1))
print("Lowest:", min(on_hand), "| highest:", max(on_hand))
print("Sorted:", sorted(on_hand))
print("Largest three:", sorted(on_hand, reverse=True)[:3])

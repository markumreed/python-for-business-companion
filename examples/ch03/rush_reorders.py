# The supplier accepts at most three rush reorders a week. Take products from the
# lowest stock up, skip stockouts (escalated separately), and stop at three.
low_stock = [
    (0, "Shower Curtain"), (1, "Quilt Full/Queen"), (7, "Hand Towel Set (4)"),
    (9, "Mattress Protector Queen"), (9, "Throw Blanket"), (10, "Bath Mat"),
]  # fmt: skip

rush = []
position = 0
while position < len(low_stock):
    units, product = low_stock[position]
    position += 1  # move on before anything can skip this line
    if units == 0:
        continue
    rush.append(product)
    if len(rush) == 3:
        break
print("Rush reorders:", rush)
print("Positions examined:", position)

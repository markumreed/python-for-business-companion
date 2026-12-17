# The same loop with the update moved below `continue`. At the first stockout the
# loop stops advancing. A guard ends it after 20 passes so this file can be run.
low_stock = [
    (0, "Shower Curtain"), (1, "Quilt Full/Queen"), (7, "Hand Towel Set (4)"),
    (9, "Mattress Protector Queen"), (9, "Throw Blanket"), (10, "Bath Mat"),
]  # fmt: skip

rush = []
position = 0
passes = 0
while position < len(low_stock) and passes < 20:
    passes += 1
    units, product = low_stock[position]
    if units == 0:
        continue  # skips the update below, so position never changes
    position += 1
    rush.append(product)
    if len(rush) == 3:
        break
print("Passes:", passes, "| position:", position, "| rush:", rush)

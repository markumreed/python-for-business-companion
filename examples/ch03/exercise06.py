units = [12, 0, 7, 10]
flagged = 0
for u in units:
    if u < 10:
        flagged += 1
print(flagged, len(units) - flagged)
print(list(range(2, 5)), list(range(3)))
print(5 > 3 and 2 > 4, 5 > 3 or 2 > 4, not 5 > 3)

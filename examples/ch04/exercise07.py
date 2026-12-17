def rate(part, whole):
    if whole == 0:
        return None
    return part / whole


results = []
for part, whole in [(3, 4), (0, 0), (2, "5")]:
    try:
        results.append(rate(part, whole))
    except TypeError:
        results.append("error")
print(results)

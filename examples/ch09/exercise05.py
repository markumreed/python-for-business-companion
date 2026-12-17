"""Exercise 5: three campaigns' rates, their average, and the pooled rate."""

clicks = [2000, 500, 100]
conversions = [40, 20, 6]

rates = [c / k for c, k in zip(conversions, clicks, strict=True)]
average = sum(rates) / len(rates)
pooled = sum(conversions) / sum(clicks)
print([round(r, 4) for r in rates], round(average, 4), round(pooled, 4))

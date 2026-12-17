"""Exercise 6: the pooled rate as a click-weighted average, before and after."""


def averages(clicks: list[int], conversions: list[int]) -> tuple[float, float, float]:
    rates = [c / k for c, k in zip(conversions, clicks, strict=True)]
    weighted = sum(r * k for r, k in zip(rates, clicks, strict=True)) / sum(clicks)
    return round(sum(rates) / len(rates), 4), round(weighted, 4), round(
        sum(conversions) / sum(clicks), 4)  # fmt: skip


print(averages([2000, 500, 100], [40, 20, 6]))
print(averages([2000, 500, 100], [40, 20, 1]))

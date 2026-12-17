# Riverside's daily net sales for March 1-3, 2026 (Chapter 2): $937.40 in all.
daily = [436.00, 178.40, 323.00]
print(list(range(len(daily))))  # the positions: 0, 1, 2

total = 0.0
for i in range(1, len(daily)):  # starts at position 1: skips March 1
    total += daily[i]
print("range(1, len(daily)):", total)

total = 0.0
for i in range(len(daily) - 1):  # stops before position 2: skips March 3
    total += daily[i]
print("range(len(daily) - 1):", total)

total = 0.0
for amount in daily:  # no positions to get wrong
    total += amount
print("for amount in daily:", total, "| sum():", sum(daily))

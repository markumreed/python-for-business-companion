# Two wordings of the loyalty discount, tested at the boundary.
# Columns: spend, "more than $100" (spend > 100), "$100 or more" (spend >= 100).
spend = 99.99
print(spend, spend > 100, spend >= 100)
spend = 100.00
print(spend, spend > 100, spend >= 100)
spend = 100.01
print(spend, spend > 100, spend >= 100)

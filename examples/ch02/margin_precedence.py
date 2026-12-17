# Gross margin for line L0005768, written two ways.
net_sales = 59.40
cost = 20.40

margin_wrong = net_sales - cost / net_sales  # division happens first
margin_right = (net_sales - cost) / net_sales  # parentheses say what we mean

print(margin_wrong)
print(margin_right)

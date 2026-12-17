# One transaction line from Riverside (S02), March 2, 2026: line L0005768.
# Three Utensil Set (6) at $22.00 each, with a $6.60 markdown on the line.
quantity = 3
unit_price = 22.00
discount = 6.60
unit_cost = 6.80

gross_sales = quantity * unit_price
net_sales = gross_sales - discount
cost = quantity * unit_cost
gross_profit = net_sales - cost
gross_margin = gross_profit / net_sales

print("Gross sales:", gross_sales)
print("Net sales:", net_sales)
print("Cost:", cost)
print("Gross profit:", gross_profit)
print("Gross margin:", gross_margin)

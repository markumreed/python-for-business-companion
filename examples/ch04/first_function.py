# A function packages a calculation so that it is written once and used many times.
def line_net_sales(quantity, unit_price, discount_amount):
    """Return one line's net sales: quantity times unit price, less the discount."""
    return quantity * unit_price - discount_amount


# Transaction T0002504 at Riverside (Chapter 2): a utensil set and a weighted blanket.
utensils = line_net_sales(3, 22.00, 6.60)
blanket = line_net_sales(1, 119.00, 0.00)
print("Utensil Set (6):", utensils)
print("Weighted Blanket 15 lb:", blanket)
print("Transaction net sales:", utensils + blanket)

# Arguments can also be passed by name. The order then no longer matters.
print(line_net_sales(discount_amount=0.00, unit_price=119.00, quantity=1))

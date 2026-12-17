# Every value has a type, and the type decides what operations mean.
quantity = 3
unit_price = 22.00
product_id = "P008"
returned = False
customer_id = None  # a guest purchase: no loyalty member

print(type(quantity), type(unit_price), type(product_id))
print(type(returned), type(customer_id))

print(100 == "100")  # a number and a piece of text are never equal
print(7 / 2, 7 // 2, 7 % 2)  # division, floor division, remainder
print(3 * "22.00")  # repetition, not multiplication

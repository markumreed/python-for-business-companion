def net_after_discount(price, discount=0.0):
    price = price - discount
    return price


price = 45.00
print(net_after_discount(price, 5.00), price)
print(net_after_discount(discount=2.50, price=20.00))
print(net_after_discount(price))

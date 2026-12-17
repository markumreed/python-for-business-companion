# Converting text to numbers, and numbers to text.
price_text = "119.00"
quantity_text = "3"

price = float(price_text)
quantity = int(quantity_text)
print(price * quantity)

print(int(22.75))  # int() drops the fractional part
print(round(22.75))  # round() goes to the nearest whole number
print(str(quantity) + " units")  # text joined to text
print(float("1234.50"), float("1,234.50".replace(",", "")))

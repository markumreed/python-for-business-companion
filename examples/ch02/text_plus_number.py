# A price that arrived as text, as values from a file or a form do.
price_text = "119.00"
quantity = 1

print(price_text * 2)  # no error, and no arithmetic either
total = price_text + quantity  # Python refuses to guess
print(total)

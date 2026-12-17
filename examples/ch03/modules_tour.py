# Two standard-library modules: os (the operating system) and string (constants).
import os
import string

files = os.listdir("data/small")  # in no particular order, so sort before printing
for name in sorted(files):
    print(name)
print("sales_sample.csv" in files)

# A product ID is a capital P followed by three digits. This one was typed with a
# capital letter O where a zero belongs.
product_id = "P0O7"
digits_only = True
for character in product_id[1:]:
    if character not in string.digits:
        digits_only = False
print(product_id, product_id[0] in string.ascii_uppercase, digits_only)

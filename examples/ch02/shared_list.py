# Ravi wants a list of the full-price lines: every line except the one with a markdown.
march_lines = [
    "L0005655", "L0005656", "L0005657", "L0005658", "L0005659", "L0005661", "L0005662",
    "L0005663", "L0005768", "L0005769", "L0005848", "L0005849", "L0005850", "L0005851",
]  # fmt: skip

full_price_lines = march_lines  # looks like a copy; it is the same list
full_price_lines.remove("L0005768")

print(len(full_price_lines), len(march_lines))  # both changed

march_lines.append("L0005768")  # put the line back
full_price_lines = march_lines.copy()  # a new list with the same items
full_price_lines.remove("L0005768")
print(len(full_price_lines), len(march_lines))

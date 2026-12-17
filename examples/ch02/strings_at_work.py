# Text values from HarborPoint's records, and what string operations do with them.
product_id = "P027"
transaction_date = "2026-03-01"
category_typed = "  kitchen "
product_name = "Air Fryer 6 qt"

print(product_id[0], product_id[1:])  # first character; everything after it
print(transaction_date[:7])  # year and month: a reporting period
print(category_typed.strip().title())  # remove spaces, then capitalize words
print(product_name.upper(), product_name.split())
print(product_name.startswith("Air"), len(product_name))

net_sales = 937.4
margin = 0.5310433112865371
print(f"Net sales ${net_sales:,.2f}; gross margin {margin:.1%}")

receipt = """HarborPoint Retail Group - Riverside
Transaction T0002504, March 2, 2026
Net sales: $178.40"""
print(receipt)

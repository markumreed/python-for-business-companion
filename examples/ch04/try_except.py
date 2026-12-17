from harborpoint_metrics import line_net_sales

# Quantities typed into a form arrive as text (Chapter 2: input() returns text).
entries = ["2", "1.5", "", "-1", "3"]
for text in entries:
    try:
        quantity = int(text)
        amount = line_net_sales(quantity, 22.00)
        print(f'"{text}" -> {amount:.2f}')
    except ValueError as error:
        print(f'"{text}" rejected: {error}')

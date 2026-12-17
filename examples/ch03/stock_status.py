# Bedding & Bath at DC-EAST, counted on Monday, March 16, 2026.
stock = [
    {"product_id": "P013", "product": "Cotton Sheet Set Queen", "on_hand": 61},
    {"product_id": "P014", "product": "Linen Duvet Cover Queen", "on_hand": 37},
    {"product_id": "P015", "product": "Down-Alternative Pillows (2)", "on_hand": 54},
    {"product_id": "P016", "product": "Bath Towel Set (6)", "on_hand": 28},
    {"product_id": "P017", "product": "Waffle Robe", "on_hand": 13},
    {"product_id": "P018", "product": "Weighted Blanket 15 lb", "on_hand": 29},
    {"product_id": "P019", "product": "Bath Mat", "on_hand": 10},
    {"product_id": "P020", "product": "Quilt Full/Queen", "on_hand": 1},
    {"product_id": "P021", "product": "Mattress Protector Queen", "on_hand": 9},
    {"product_id": "P022", "product": "Shower Curtain", "on_hand": 0},
    {"product_id": "P023", "product": "Throw Blanket", "on_hand": 9},
    {"product_id": "P024", "product": "Hand Towel Set (4)", "on_hand": 7},
]
reorder_point = 10  # reorder at 10 units or fewer

stockouts = []  # collections that the loop fills
reorders = []
enough = 0  # a counter
for item in stock:
    if item["on_hand"] == 0:
        stockouts.append(item["product"])
    elif item["on_hand"] <= reorder_point:
        reorders.append(item["product"])
    else:
        enough += 1

print("Products checked:", len(stock))
print("Stockouts:", stockouts)
print("Reorder:", len(reorders))
for product in reorders:
    print("  ", product)
print("Enough on hand:", enough)

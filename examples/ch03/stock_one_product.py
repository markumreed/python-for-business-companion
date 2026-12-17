# Ravi's rule: no units on hand is a stockout; 10 or fewer means reorder.
on_hand = 0

if on_hand == 0:
    status = "stockout"
elif on_hand <= 10:
    status = "reorder"
else:
    status = "enough on hand"
print("Tests in Ravi's order:", status)

# The same tests in the other order. Python takes the first true condition.
if on_hand <= 10:
    status = "reorder"
elif on_hand == 0:
    status = "stockout"  # never reached: 0 <= 10 is already true
else:
    status = "enough on hand"
print("Tests reversed:", status)

# Illustrative AI response (constructed for teaching). Asked to "write the commission
# function and a test for it," the assistant returned both. They share one mistake.
def affiliate_commission(revenue):
    if revenue > 2000:
        return round(revenue * 0.12, 2)
    return round(revenue * 0.08, 2)


def test_commission():
    revenue = 2500.00
    expected = round(revenue * 0.12, 2)  # the expected value repeats the formula
    assert affiliate_commission(revenue) == expected


# --- Jordan's review (not part of the AI response) ---
test_commission()
print("The assistant's test passed.")
print("Known input: 2,500.00 should earn 160.00 + 60.00 = 220.00; the function gives",
      affiliate_commission(2500.00))  # fmt: skip
print("At the tier and one cent above:", affiliate_commission(2000.00),
      affiliate_commission(2000.01))  # fmt: skip

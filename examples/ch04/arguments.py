def affiliate_commission(revenue, base_rate=0.08, bonus_rate=0.12, tier=2000.00):
    """Return a week's commission: base rate up to the tier, bonus rate above it."""
    if revenue <= tier:
        commission = revenue * base_rate
    else:
        commission = tier * base_rate + (revenue - tier) * bonus_rate
    return round(commission, 2)


week = 3383.43  # attributed revenue, partner network, week of March 2, 2026
print(affiliate_commission(week))  # all defaults: 8% up to $2,000, 12% above
print(affiliate_commission(week, 0.08, 0.15))  # positional: which rate is 0.15?
print(affiliate_commission(week, bonus_rate=0.15))  # keyword: says what changes
print(affiliate_commission(revenue=1943.19))  # a week below the tier

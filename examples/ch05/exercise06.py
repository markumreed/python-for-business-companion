# %% Cell 1
returned_net = 0.0
net_total = 26230.20  # all 300 lines, returned ones included

# %% Cell 2
returned_net = 706.00  # the 9 returned lines
net_total = net_total - returned_net

# %% Cell 3
print(f"Net sales: ${net_total:,.2f}")

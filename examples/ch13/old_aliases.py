"""Frequency aliases change between pandas versions: "M" is no longer month end."""

import pandas as pd

from finance_data import sales_lines

daily = sales_lines().groupby("transaction_date")["net_sales"].sum()
print("pandas", pd.__version__)
for alias in ["M", "ME", "MS"]:
    try:
        first = daily.resample(alias).sum().index[0]
        print(f'"{alias}": first label {first:%Y-%m-%d}')
    except ValueError as error:
        print(f'"{alias}": ValueError:', str(error).split("(")[-1].strip('")'))

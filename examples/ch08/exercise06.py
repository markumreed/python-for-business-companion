"""Exercise 6: predict each printed line before running this program."""

import pandas as pd

products = pd.DataFrame({
    "product": ["Kettle", "Towel", "Candle"],
    "net_sales": [8000.0, 1000.0, 1000.0],
    "gross_profit": [2000.0, 600.0, 700.0],
})
products["margin"] = products["gross_profit"] / products["net_sales"]
print(products["margin"].tolist())
print(round(products["margin"].mean(), 4),
      products["gross_profit"].sum() / products["net_sales"].sum())  # fmt: skip
weights = products["net_sales"] / products["net_sales"].sum()
print(round((products["margin"] * weights).sum(), 4))
print(products["net_sales"].rank(ascending=False).tolist(),
      products["gross_profit"].rank(ascending=False).tolist())  # fmt: skip

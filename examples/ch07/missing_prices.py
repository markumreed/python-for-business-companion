"""Missing unit prices: three treatments and what each does to the figures."""

import pandas as pd

raw = pd.read_csv("data/raw/sales_export_raw.csv")
missing = raw["unit_price"].isna()
print("Lines with no unit price:", missing.sum(), "| transactions:",
      raw.loc[missing, "transaction_id"].nunique())  # fmt: skip
print(raw[missing].groupby(["store_id", "transaction_date"]).size().to_string())

# The dictionary says list prices did not change in 2026. Check it in the data.
prices_per_product = raw.groupby("product_id")["unit_price"].nunique()
print("Most distinct prices for any one product:", prices_per_product.max())
list_price = raw.groupby("product_id")["unit_price"].max()  # each product's one price
needed = raw.loc[missing, "product_id"]
print("Missing-price products with a price on other lines:",
      needed.map(list_price).notna().all())  # fmt: skip


def kept_net_sales(lines: pd.DataFrame) -> float:
    kept = lines[~lines["returned"]]
    return (kept["quantity"] * kept["unit_price"] - kept["discount_amount"]).sum()


dropped = raw[~missing]
zero = raw.assign(unit_price=raw["unit_price"].fillna(0))
recovered = raw.copy()
recovered.loc[missing, "unit_price"] = needed.map(list_price)
s07_march = (raw["store_id"] == "S07") & raw["transaction_date"].str.startswith(
    "2026-03"
)
print(f"{'Treatment':<22}{'Lines':>7}{'S07 March net':>16}{'Whole file net':>17}")
for name, lines in [("drop the lines", dropped), ("price = 0", zero),
                    ("recover list price", recovered)]:  # fmt: skip
    s07 = kept_net_sales(lines[s07_march[lines.index]])
    whole = kept_net_sales(lines)
    print(f"{name:<22}{len(lines):>7}{s07:>16,.2f}{whole:>17,.2f}")
zero_net = zero["quantity"] * zero["unit_price"] - zero["discount_amount"]
print("Lowest line net sales with price = 0:", zero_net.min())

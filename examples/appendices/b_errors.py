"""Appendix B: common pandas errors, caught so that their messages can be read."""

import textwrap

import pandas as pd

lines = pd.DataFrame({"store_id": ["S01", "S02"], "net_sales": [10.0, 20.0]})
stores = pd.DataFrame(
    {"store_id": ["S01", "S01"], "store_type": ["Flagship", "Outlet"]}
)

attempts = {
    "a column that does not exist": lambda: lines["revenue"],
    "a lookup key that is not unique": lambda: lines.merge(
        stores, on="store_id", validate="many_to_one"
    ),
    "the removed month alias": lambda: pd.date_range("2026-01-01", periods=2, freq="M"),
    "text that is not a number": lambda: pd.Series(["1.50", "n/a"]).astype(float),
}
for name, attempt in attempts.items():
    try:
        attempt()
    except Exception as error:  # show the type and the message, not the traceback
        message = textwrap.shorten(str(error), width=70, placeholder=" ...")
        print(f"{name}:\n    {type(error).__name__}: {message}")

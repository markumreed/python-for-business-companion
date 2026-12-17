"""Chapter 9's campaign measures, reused unchanged (HarborPoint is fictional).

Every measure is a ratio of sums: add up a group's counts and dollars, then divide.
Applied to single weeks, the same function gives each week's own measures.
"""

import pandas as pd

COUNTS = ["impressions", "clicks", "conversions", "spend", "attributed_revenue"]


def add_measures(table: pd.DataFrame) -> pd.DataFrame:
    """Add the data dictionary's five campaign measures to summed columns."""
    table = table.copy()
    table["ctr"] = table["clicks"] / table["impressions"]
    table["conversion_rate"] = table["conversions"] / table["clicks"]
    table["cpc"] = table["spend"] / table["clicks"]
    table["cpa"] = table["spend"] / table["conversions"]
    table["roas"] = table["attributed_revenue"] / table["spend"]
    return table


def summarize(weeks: pd.DataFrame, by) -> pd.DataFrame:
    """Sum each group's counts and dollars, then compute the measures from the sums."""
    sums = weeks.groupby(by)[COUNTS].sum()
    sums.insert(0, "weeks", weeks.groupby(by).size())
    return add_measures(sums)

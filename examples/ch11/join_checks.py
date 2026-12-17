"""Checks to run on a table before and after a join (Chapter 11)."""

import pandas as pd


def key_report(table: pd.DataFrame, key: str | list[str]) -> dict:
    """Rows, distinct (non-missing) key values, missing keys, and whether the key is
    a primary key: unique in every row and never missing."""
    columns = [key] if isinstance(key, str) else key
    keys = table[columns]
    missing = int(keys.isna().any(axis=1).sum())
    distinct = len(keys.dropna().drop_duplicates())
    return {
        "rows": len(table),
        "distinct": distinct,
        "missing": missing,
        "primary_key": distinct == len(table) and missing == 0,
    }


def snapshot(table: pd.DataFrame, key: str, money: str) -> dict:
    """What a join must preserve: rows, distinct key values, and a money total."""
    return {
        "rows": len(table),
        "distinct": table[key].nunique(),
        "total": round(float(table[money].sum()), 2),
    }

"""Appendix I (optional): two measure functions, tested by test_i_measures.py."""


def percentage_change(prior: float, current: float) -> float:
    """(current - prior) / prior; refuse a prior of zero, where change is undefined."""
    if prior == 0:
        raise ValueError("percentage change is undefined when the prior value is 0")
    return (current - prior) / prior


def gross_margin(net_sales: list[float], cogs: list[float]) -> float:
    """Ratio of sums over lines with a known cost (None marks an unknown cost)."""
    pairs = zip(net_sales, cogs, strict=True)
    known = [(sale, cost) for sale, cost in pairs if cost is not None]
    total_sales = sum(sale for sale, _ in known)
    return (total_sales - sum(cost for _, cost in known)) / total_sales

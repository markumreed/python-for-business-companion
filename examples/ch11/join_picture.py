"""Draw the two small tables and a line for every pair of rows a join would match."""

import matplotlib.pyplot as plt
import pandas as pd

lines = pd.read_csv("data/small/join_sales.csv")
products = pd.read_csv("data/small/join_products.csv")
BLUE, GRAY, INK = "#257de0", "#767676", "#1f1f1f"
ROW, LEFT_X, RIGHT_X, WIDTH = 0.6, 0.0, 5.6, 3.9


def draw_table(ax, table, columns, x, title, unmatched):
    """Draw one table as boxed rows; a row with no partner is dashed and labeled."""
    top = len(table) * ROW
    ax.text(x, top + 0.55, title, fontsize=10, weight="bold", color=INK)
    for name, offset in columns.items():
        ax.text(x + offset, top + 0.12, name, fontsize=8.5, color=GRAY)
    for i, row in enumerate(table.itertuples(index=False)):
        y = top - (i + 1) * ROW
        missing = row.product_id in unmatched
        ax.add_patch(plt.Rectangle((x, y), WIDTH, ROW, fill=False, lw=0.8,
                                   ls="--" if missing else "-", ec=GRAY))  # fmt: skip
        for name, offset in columns.items():
            value = getattr(row, name)
            text = f"{value:.2f}" if isinstance(value, float) else str(value)
            ax.text(x + offset, y + ROW / 2, text, va="center", fontsize=9,
                    color=GRAY if missing else INK)  # fmt: skip
        if missing:
            ax.text(x + WIDTH + 0.1, y + ROW / 2, "no match", va="center",
                    fontsize=8.5, style="italic", color=GRAY)  # fmt: skip


right_ids = set(products["product_id"])
left_ids = set(lines["product_id"])
fig, ax = plt.subplots(figsize=(8.5, 3.4), layout="constrained")
draw_table(ax, lines, {"line_id": 0.12, "product_id": 1.2, "net_sales": 2.5}, LEFT_X,
           "join_sales.csv (4 lines)", left_ids - right_ids)  # fmt: skip
draw_table(ax, products, {"product_id": 0.12, "category": 1.3, "supplier_id": 2.95},
           RIGHT_X, "join_products.csv (4 rows)", right_ids - left_ids)  # fmt: skip

pairs = 0
top = len(lines) * ROW
for i, left in enumerate(lines.itertuples(index=False)):
    for k, right in enumerate(products.itertuples(index=False)):
        if left.product_id == right.product_id:
            y1 = top - (i + 0.5) * ROW
            y2 = top - (k + 0.5) * ROW
            ax.plot([LEFT_X + WIDTH, RIGHT_X], [y1, y2], color=BLUE, lw=1.6)
            pairs += 1
            print(f"{left.line_id} {left.product_id} -> product row {k + 1} "
                  f"({right.supplier_id})")  # fmt: skip
ax.set_xlim(-0.1, RIGHT_X + WIDTH + 1.0)
ax.set_ylim(-0.1, top + 0.9)
ax.axis("off")
fig.savefig("figures/join_matches.png", dpi=150)
print("Matched pairs (rows an inner join returns):", pairs)

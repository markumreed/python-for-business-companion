"""One chart with each supplier's rate in each service level and overall."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from ops_data import delivered_shipments, rate_table

delivered = delivered_shipments()
rates = rate_table(delivered, ["supplier_id", "service_level"])["rate"].unstack()
rates["Overall"] = rate_table(delivered, "supplier_id")["rate"]
long = rates.reset_index().melt(id_vars="supplier_id", var_name="measure",
                                value_name="rate")  # fmt: skip
long["percent"] = long["rate"] * 100
order = rates.sort_values("Overall", ascending=False).index.tolist()

fig, ax = plt.subplots(figsize=(8, 4.5))
# The table is already one row per point, so no estimate and no error bar is drawn.
sns.pointplot(data=long, x="percent", y="supplier_id", hue="measure", order=order,
              hue_order=["Standard", "Overall", "Priority"], linestyle="none",
              markers=["o", "D", "s"], errorbar=None, ax=ax)  # fmt: skip
ax.set_xlabel("Shipments delivered on time (%)")
ax.set_ylabel("Supplier (sorted by overall rate)")
ax.set_title("SUP03 has the highest rate within each service level, not overall")
ax.set_xlim(55, 100)
ax.legend(title="Delivered shipments", loc="upper left")
fig.tight_layout()
fig.savefig("figures/on_time_dots.png", dpi=150)

# The plotted points are the table's values.
plotted = sorted(round(float(x), 2) for line in ax.lines
                 for x in line.get_xdata())  # fmt: skip
print("Points:", len(plotted), "| equal the table:",
      plotted == sorted(round(float(x), 2) for x in long["percent"]))  # fmt: skip
print(pd.DataFrame({"SUP03": rates.loc["SUP03"], "SUP01": rates.loc["SUP01"]})
      .mul(100).round(1).to_string())  # fmt: skip

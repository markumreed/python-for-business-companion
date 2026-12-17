"""What seaborn's contexts scale and what its styles switch on."""

import seaborn as sns

print("context    font  title  ticks  line")
for context in ["paper", "notebook", "talk", "poster"]:
    rc = sns.plotting_context(context)
    print(f"{context:<9}{rc['font.size']:>6.1f}{rc['axes.titlesize']:>7.1f}"
          f"{rc['xtick.labelsize']:>7.1f}{rc['lines.linewidth']:>6.2f}")  # fmt: skip

for style in ["white", "whitegrid", "ticks"]:
    rc = sns.axes_style(style)
    print(f"{style:<10} grid={rc['axes.grid']}  tick marks={rc['xtick.bottom']}")

"""What a correlation coefficient measures, on small series whose answer is known."""

import pandas as pd

spend = pd.Series([1, 2, 3, 4, 5, 6])
print("Rises together exactly:  ", spend.corr(spend * 3 + 10))
print("Falls as the other rises:", spend.corr(100 - spend * 2))
print("No straight-line pattern:", round(spend.corr(pd.Series([5, 1, 4, 4, 1, 5])), 3))
print("One series constant:     ", spend.corr(pd.Series([7, 7, 7, 7, 7, 7])))

# Six ordinary weeks with no pattern, then one week in which both were high.
weeks = pd.DataFrame({"spend": [2, 3, 2, 3, 2, 3, 9],
                      "sales": [6, 4, 4, 6, 5, 5, 12]})  # fmt: skip
print("\nAll seven weeks:   ", round(weeks["spend"].corr(weeks["sales"]), 3))
first_six = weeks.iloc[:6]
print("Without the last:  ", round(first_six["spend"].corr(first_six["sales"]), 3))

## Verification checklist

The standard procedure for every substantial case (Appendix F explains each item).

**A. Inspect the data**

- [ ] Identify what each row represents.
- [ ] Review column names and definitions.
- [ ] Confirm data types.
- [ ] Inspect missing values.
- [ ] Inspect duplicate records.
- [ ] Identify invalid or unusual values.
- [ ] Confirm the relevant reporting period.

**B. Verify data preparation**

- [ ] Preserve the original dataset.
- [ ] Document cleaning decisions.
- [ ] Explain removed or modified records.
- [ ] Reconcile record counts.
- [ ] Identify unresolved quality problems.
- [ ] Validate joins where applicable.

**C. Verify calculations**

- [ ] Independently verify at least three individual records.
- [ ] Independently verify at least one aggregate total outside Python.
- [ ] Confirm business measure definitions.
- [ ] Confirm units of measurement.
- [ ] Confirm denominators.
- [ ] Reconcile grouped and overall totals.
- [ ] Check boundary and exceptional cases.

**D. Verify visualizations**

- [ ] Compare plotted values with verified summary tables.
- [ ] Confirm the chart type is appropriate.
- [ ] Confirm titles and axis labels.
- [ ] Confirm units and categories.
- [ ] Inspect scales and transformations.
- [ ] Identify misleading aggregations.
- [ ] Confirm that missing values and missing groups are treated appropriately.

**E. Verify reproducibility**

- [ ] Restart the notebook runtime.
- [ ] Run all cells in order.
- [ ] Confirm that required datasets are available.
- [ ] Confirm that dependencies are documented.
- [ ] Confirm that results are reproducible.
- [ ] Record the corresponding repository version.

**F. Verify the recommendation**

- [ ] Confirm that the recommendation addresses the business question.
- [ ] Connect the recommendation to specific verified results.
- [ ] Consider reasonable alternative interpretations.
- [ ] Identify at least one consequential analytical limitation.
- [ ] Identify information that could change the recommendation.
- [ ] Avoid unsupported causal or predictive claims.

A second AI-generated answer is not an independent check. Re-executing the same
incorrect formula is not verification. Passing these checks is evidence of correctness
within the checked conditions, not proof that every aspect of the analysis is correct.

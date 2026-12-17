# Business Case 3 · Operations Analytics

*Python for Business in the Age of AI*, Chapters 11 and 12

HarborPoint Retail Group is a fictional home-goods retailer, and every record in this
case is synthetic. You are an analyst on HarborPoint's analytics team. Tomás Herrera,
Director of Fulfillment Operations, has asked the team for evidence before the January
supplier reviews and the choice of next quarter's improvement projects (read
`memo.md`).

## The business question

> Which suppliers, fulfillment processes, or operational locations should HarborPoint
> prioritize for improvement?

"Prioritize" is a decision about where limited improvement effort goes: which
suppliers enter their reviews with an improvement plan, which step of fulfillment gets
a project, and whether a distribution center needs attention. Your answer is a
recommendation of a next action, supported by verified figures and honest about what
the figures cannot show. It is not a forecast, and it does not claim to know what
caused a difference.

## What is in this folder

| File | What it is |
| :--- | :--- |
| `README.md` | This brief |
| `memo.md` | Tomás Herrera's request |
| `data-notes.md` | What the data team and operations have confirmed |
| `data/orders.csv` | One row per online order: date, customer segment, service level, status |
| `data/order_lines.csv` | One row per online order line: order, product, quantity, price |
| `data/shipments_case_raw.csv` | One row per shipment, as the supplier portals export them, raw |
| `data/products_case_raw.csv` | The product master as merchandising exports it, raw |
| `data/suppliers.csv` | One row per drop-ship supplier |
| `data/inventory_case_raw.csv` | Weekly snapshots of units on hand at each distribution center, raw |
| `case3_operations_starter.ipynb` | The starter notebook: your working file and submission |
| `templates.md` | The documentation templates the case requires |
| `ai-decision-record.md` | The prompt for your AI decision record |

The columns follow HarborPoint's tables of the same names, defined in
`datasets/data-dictionary.md`, which also defines the on-time delivery rate,
fulfillment time, and stockout rate. In `order_lines.csv`, `transaction_id` is the
order's ID. Use the dictionary's definitions; where you need one that is not there,
write it in your business measure record.

**The case data is not the chapters' data.** It is a separate synthetic extract built
for this case. It describes the same fictional company, suppliers, and products, but its
orders and shipments are its own, so its counts and rates differ from the chapters'
files. Problems of the kinds Chapters 11 and 12 taught are present in different places,
and at least one kind of problem the chapters did not show is present too. Apply the
method; do not copy a chapter's figures, repairs, or conclusions.

## What to do

The case has two stages. Complete Stage 1 after Chapter 11 and Stage 2 after Chapter 12.
Both are done in the starter notebook; rename it `case3_operations.ipynb` in your
repository.

**Stage 1 · Keys, joins, and repairs (after Chapter 11)**

1. Complete the business question record and a business measure record for every
   operations measure you will use, with its denominator.
2. Inspect every file (checklist A below): what one row is, the key of each table, and
   whether the key is unique and never missing. Check that each record's values are
   possible and consistent with the business rules in `data-notes.md`, not only that
   they are present. (Checks that need arithmetic on dates can wait for Stage 2;
   Chapter 12 shows how.)
3. Before each join, write the relationship, the key, the join type, and the rows you
   predict. Join with `validate` and `indicator`, investigate every unmatched and
   duplicated key, and complete a join reconciliation record (rows, distinct keys, and
   shipping cost before and after each join).
4. Repair what the evidence supports, flag every repaired record, leave the raw files
   unchanged, and write the repaired tables with a cleaning log whose verifications are
   computed.

**Stage 2 · Measures, comparisons, and recommendation (after Chapter 12)**

5. Calculate on-time delivery rates, fulfillment time, and stockout rates with stated
   denominators, and say which records each excludes and why.
6. Compare suppliers within meaningful subgroups as well as overall. Investigate the
   composition of each group and what the groups mean for the business, and decide
   which comparison suits supplier evaluation.
7. Describe the variability of fulfillment time with medians, quartiles, a high
   percentile, and a box plot, not only means.
8. Examine at least one fulfillment process (for example, the stages of fulfillment or
   orders split across suppliers) and at least one location comparison.
9. Identify any aggregate comparison that would mislead, and show the comparison that
   replaces it. Complete a comparison record.
10. Independently verify at least three individual shipments or orders and at least one
    grouped rate outside pandas (by hand, in a spreadsheet, or with the standard
    library).
11. Write a recommendation to Tomás of 300 to 450 words that keeps findings,
    interpretations, and the recommendation apart, names the strength of the evidence
    for each priority, and states the limitations that matter.
12. Complete the AI interaction log and the AI decision record
    (`ai-decision-record.md`), then restart the runtime, run all cells, and publish.

## The verification checklist

Every item below must be visible in your notebook, as code, output, or a record.

**A. Inspect the data.** Identify what each row represents. Review column names and
definitions. Confirm data types. Identify primary keys and check them. Inspect missing
values and missing periods. Inspect duplicate records and duplicate keys. Identify
invalid, impossible, inconsistent, or unusual values. Confirm the reporting period.

**B. Verify data preparation.** Preserve the original datasets. Predict and validate
every join. Reconcile rows, distinct keys, and totals before and after each join.
Document repairs and the evidence for each. Identify unresolved quality problems.

**C. Verify calculations.** Independently verify at least three individual records.
Independently verify at least one grouped rate outside Python. Confirm business measure
definitions and denominators. Confirm that grouped counts reconcile to the totals.
Check boundary and exceptional cases.

**D. Verify visualizations.** Compare plotted values with verified summary tables.
Confirm the chart type is appropriate. Confirm titles, axis labels, units, and
categories. Inspect scales. Identify misleading aggregations. Confirm that missing
periods are shown as missing.

**E. Verify reproducibility.** Restart the notebook runtime. Run all cells in order.
Confirm that required datasets are available. Confirm that dependencies are documented.
Confirm that results are reproducible. Record the corresponding repository version.

**F. Verify the recommendation.** Confirm that the recommendation addresses the business
question. Connect the recommendation to specific verified results. Consider reasonable
alternative interpretations. Identify at least one consequential analytical limitation.
Identify information that could change the recommendation. Avoid unsupported causal or
predictive claims.

A second AI-generated answer is not an independent check, and re-running the same
formula is not verification.

## Using AI in this case

Use an AI assistant for at least two consequential tasks, such as proposing a join plan,
writing a grouped rate calculation, suggesting subgroups to investigate, or critiquing a
comparison you made. Prompt it with CRIT (context, role, interview, task), evaluate
each suggestion against the data notes, the data dictionary, and an independent check,
and record what you accepted, modified, or rejected in the AI interaction log. Any
assistant you have free access to is acceptable; no paid subscription or paid API is
required. Make your join predictions and compute at least one subgroup rate by hand
without AI assistance. Never paste credentials or personal data into an assistant; this
case contains neither.

## Publishing

Publish only the case files, your notebook, and the outputs your notebook writes. All of
them are synthetic. Never commit a password, token, or key; if one is published by
accident, revoke or rotate it first and clean the repository history afterward.

## How the case is assessed

| Criterion | Weight |
| :--- | ---: |
| Question, measures, and denominators | 15% |
| Data integration and preparation | 20% |
| Comparisons and charts | 20% |
| Verification | 25% |
| Recommendation and AI decision record | 20% |
| Total | 100% |

A notebook that runs, uses sophisticated code, or draws attractive charts does not earn
a high grade on that account. The grade rests on whether you understand, explain,
verify, and can defend each figure and decision.

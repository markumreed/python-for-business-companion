# Business Case 1 · Sales Analytics

*Python for Business in the Age of AI*, Chapters 7 and 8

HarborPoint Retail Group is a fictional home-goods retailer, and every record in this
case is synthetic. You are an analyst on HarborPoint's analytics team. Ravi Mehta, Vice
President of Merchandising, has asked the team for evidence before the January
merchandising review (read `memo.md`).

## The business question

> Which products, stores, or regions should HarborPoint prioritize to improve sales and
> profitability, based on observed performance?

"Prioritize" is a decision about where to put buying, floor space, and management
attention. Your answer is a recommendation of one or two priorities, supported by
verified figures and honest about what the figures cannot show. It is not a forecast,
and it does not claim to know why a store or product performs as it does.

## What is in this folder

| File | What it is |
| :--- | :--- |
| `README.md` | This brief |
| `memo.md` | Ravi Mehta's request |
| `data-notes.md` | What the data team has confirmed about the extract |
| `data/sales_export_case_raw.csv` | The case extract: one row per sales line, raw |
| `data/stores.csv` | One row per store: name, region, type, opening date, size |
| `case1_sales_starter.ipynb` | The starter notebook: your working file and submission |
| `templates.md` | The documentation templates the case requires |
| `ai-decision-record.md` | The prompt for your AI decision record |

The columns of the extract are those of HarborPoint's sales export, defined in
`datasets/data-dictionary.md`, which also defines the business measures (net sales,
gross profit, gross margin, average transaction value). Use those definitions; where you
need one that is not there, write it in your business measure record.

**The case data is not the chapters' data.** It is a separate synthetic extract built
for this case. It describes the same fictional company, stores, and products, but its
records are its own: totals, rankings, and data problems all differ from the chapters'
files. Problems of the kinds Chapter 7 taught are present in different places and
amounts, and at least one kind of problem the chapter did not show is present too.
Apply the method; do not copy a chapter's figures, cleaning rules, or conclusions.

## What to do

The case has two stages. Complete Stage 1 after Chapter 7 and Stage 2 after Chapter 8.
Both are done in the starter notebook; rename it `case1_sales.ipynb` in your repository.

**Stage 1 · Question, inspection, and preparation (after Chapter 7)**

1. Complete the business question record and a business measure record for the sales
   and profitability measures you will use.
2. Inspect the extract (checklist A below) and record every data-quality problem in the
   data-quality assessment, with its evidence.
3. Write a cleaning program that leaves the raw file unchanged, writes a cleaned file
   and an exclusions file, and builds a cleaning log in which every step has a
   computed verification.
4. Reconcile record counts: raw rows = retained rows + excluded rows, and say which
   problems remain unresolved.

**Stage 2 · Analysis, verification, and recommendation (after Chapter 8)**

5. Calculate total and grouped sales and the profit-related measures, by product,
   category, store, and region at least. Reconcile every grouped table to the total.
6. Compare segments on measures that suit the decision, with a comparison record for
   each comparison your recommendation relies on.
7. Create at least two informative charts of verified tables and complete a chart
   verification record for each.
8. Independently verify at least three individual records and at least one aggregate
   total outside Python (by hand, in a spreadsheet, or with the standard library), and
   complete the calculation verification record.
9. State the limitations that matter to the decision.
10. Write a recommendation to Ravi of 300 to 450 words: what to prioritize, the verified
    evidence for it, a reasonable alternative interpretation, at least one consequential
    limitation, and what information could change the recommendation.
11. Complete the AI interaction log and the AI decision record
    (`ai-decision-record.md`).
12. Restart the runtime, run all cells, and publish the notebook, its outputs, and a
    short README section to your course repository.

## The verification checklist

Every item below must be visible in your notebook, as code, output, or a record.

**A. Inspect the data.** Identify what each row represents. Review column names and
definitions. Confirm data types. Inspect missing values. Inspect duplicate records.
Identify invalid or unusual values. Confirm the relevant reporting period.

**B. Verify data preparation.** Preserve the original dataset. Document cleaning
decisions. Explain removed or modified records. Reconcile record counts. Identify
unresolved quality problems. Validate joins where applicable.

**C. Verify calculations.** Independently verify at least three individual records.
Independently verify at least one aggregate total outside Python. Confirm business
measure definitions. Confirm units of measurement. Confirm denominators. Reconcile
grouped and overall totals. Check boundary and exceptional cases.

**D. Verify visualizations.** Compare plotted values with verified summary tables.
Confirm the chart type is appropriate. Confirm titles and axis labels. Confirm units and
categories. Inspect scales and transformations. Identify misleading aggregations.
Confirm that missing values and missing groups are treated appropriately.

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

Use an AI assistant for at least two consequential tasks, such as proposing a cleaning
plan, writing a grouped calculation, or drafting a chart. Prompt it with CRIT (context,
role, interview, task), evaluate each suggestion against the data dictionary and an
independent check, and record what you accepted, modified, or rejected in the AI
interaction log. Any assistant you have free access to is acceptable; no paid
subscription or paid API is required. Do the first inspection of the extract and the
hand verification of records without AI assistance. Never paste credentials or
personal data into an assistant; this case contains neither, and it should stay that
way.

## Publishing

Publish only the case files, your notebook, and the outputs your notebook writes. All of
them are synthetic. Never commit a password, token, or key; if one is published by
accident, revoke or rotate it first and clean the repository history afterward.

## How the case is assessed

| Criterion | Weight |
| :--- | ---: |
| Question and measures | 15% |
| Data preparation | 20% |
| Comparisons and charts | 20% |
| Verification | 25% |
| Recommendation and AI decision record | 20% |
| Total | 100% |

A notebook that runs, uses sophisticated code, or draws attractive charts does not earn
a high grade on that account. The grade rests on whether you understand, explain,
verify, and can defend each figure and decision.

# Business Case 2 · Marketing Analytics

*Python for Business in the Age of AI*, Chapters 9 and 10

HarborPoint Retail Group is a fictional home-goods retailer, and every record in this
case is synthetic. You are an analyst on HarborPoint's analytics team. Claire Brennan,
Vice President of Marketing, has asked the team for evidence before the January budget
meeting (read `memo.md`).

## The business question

> How should HarborPoint allocate its marketing resources based on observed campaign
> performance?

"Allocate" is a decision about next year's advertising money: how much goes to each
channel and campaign, and whether to change the split at all. Your answer is a
recommendation of a next action, supported by verified figures and honest about what
the figures cannot show. If the descriptive data are not strong enough to justify a
large change, a recommendation to gather more evidence or run a limited trial is a
legitimate answer. It is not a forecast, and it does not claim to know what the
advertising caused.

## What is in this folder

| File | What it is |
| :--- | :--- |
| `README.md` | This brief |
| `memo.md` | Claire Brennan's request |
| `data-notes.md` | What the data team and finance have confirmed |
| `data/campaigns_case_raw.csv` | The case extract: one row per campaign per week, raw |
| `data/orders.csv` | One row per online order: date, customer segment, service level, status |
| `case2_marketing_starter.ipynb` | The starter notebook: your working file and submission |
| `templates.md` | The documentation templates the case requires |
| `ai-decision-record.md` | The prompt for your AI decision record |

The columns of both files are those of HarborPoint's `campaigns.csv` and `orders.csv`,
defined in `datasets/data-dictionary.md`, which also defines the campaign measures
(click-through rate, conversion rate, cost per click, cost per acquisition, return on
advertising spend). Use those definitions; where you need one that is not there, write
it in your business measure record.

**The case data is not the chapters' data.** It is a separate synthetic extract built
for this case. It describes the same fictional company and the same ten campaigns, but
its weeks are its own: totals, rates, rankings, and data problems all differ from the
chapters' files. Problems of the kinds Chapters 7, 9, and 10 taught are present in
different places, and at least one kind of problem the chapters did not show is
present too. Apply the method; do not copy a chapter's figures, corrections, or
conclusions.

## What to do

The case has two stages. Complete Stage 1 after Chapter 9 and Stage 2 after Chapter 10.
Both are done in the starter notebook; rename it `case2_marketing.ipynb` in your
repository.

**Stage 1 · Question, inspection, measures, and charts (after Chapter 9)**

1. Complete the business question record and a business measure record for every
   marketing measure you will use, with its denominator.
2. Inspect the extract (checklist A below) and record every data-quality problem in the
   data-quality assessment, with its evidence. Check that each week's values are
   possible, not only that they are present.
3. Write a cleaning program that leaves the raw file unchanged, writes a cleaned file,
   and builds a cleaning log in which every step has a computed verification.
   Reconcile record counts.
4. Calculate the campaign measures by campaign and by channel as ratios of sums, compare
   absolute and normalized performance, and draw at least two verified charts.

**Stage 2 · Comparisons, communication, and recommendation (after Chapter 10)**

5. Compare the platforms' attributed conversions with the online orders actually
   placed, week by week, and say what the comparison means for every measure built on
   conversions.
6. Set ROAS against the break-even ROAS implied by the online gross margin in
   `data-notes.md`, and keep efficiency, sales contribution, and profitability apart.
7. Treat weeks with no row correctly, and state which denominator each per-week figure
   uses.
8. Design at least two charts for the budget meeting: accurate titles, labeled axes
   with units, scales that do not exaggerate, and color that never carries meaning
   alone. Complete a chart verification record for each.
9. Independently verify at least three individual weeks and at least one aggregate
   total outside pandas (by hand, in a spreadsheet, or with the standard library).
10. Consider at least one alternative explanation for a pattern your recommendation
    relies on, and state the limitations of the marketing data that matter.
11. Write a recommendation to Claire of 300 to 450 words that keeps findings,
    interpretations, and the recommendation apart and proposes a defensible next action.
12. Complete the AI interaction log and the AI decision record
    (`ai-decision-record.md`), then restart the runtime, run all cells, and publish.

## The verification checklist

Every item below must be visible in your notebook, as code, output, or a record.

**A. Inspect the data.** Identify what each row represents. Review column names and
definitions. Confirm data types. Inspect missing values and missing periods. Inspect
duplicate records. Identify invalid, impossible, or unusual values. Confirm the
reporting period.

**B. Verify data preparation.** Preserve the original dataset. Document cleaning
decisions. Explain removed or modified records. Reconcile record counts. Identify
unresolved quality problems.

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

Use an AI assistant for at least two consequential tasks, such as proposing an
inspection plan, writing a grouped calculation, drafting a chart, or critiquing a chart
you made. Prompt it with CRIT (context, role, interview, task), evaluate each suggestion
against the data dictionary and an independent check, and record what you accepted,
modified, or rejected in the AI interaction log. Any assistant you have free access to
is acceptable; no paid subscription or paid API is required. Do the first inspection of
the extract and the hand verification of weeks without AI assistance. Never paste
credentials or personal data into an assistant; this case contains neither.

## Publishing

Publish only the case files, your notebook, and the outputs your notebook writes. All of
them are synthetic. Never commit a password, token, or key; if one is published by
accident, revoke or rotate it first and clean the repository history afterward.

## How the case is assessed

| Criterion | Weight |
| :--- | ---: |
| Question, measures, and denominators | 15% |
| Data preparation | 20% |
| Comparisons and charts | 20% |
| Verification | 25% |
| Recommendation and AI decision record | 20% |
| Total | 100% |

A notebook that runs, uses sophisticated code, or draws attractive charts does not earn
a high grade on that account. The grade rests on whether you understand, explain,
verify, and can defend each figure and decision.

# Business Case 4 · Financial Analysis

*Python for Business in the Age of AI*, Chapters 13 and 14

HarborPoint Retail Group is a fictional home-goods retailer, and every record in this
case is synthetic. You are an analyst on HarborPoint's analytics team. Adaeze Okonkwo,
the chief financial officer, has asked the team for a recommendation before the
February board meeting (read `memo.md`).

## The business question

> Based on historical financial performance, where should HarborPoint focus management
> attention to improve profitability?

"Focus management attention" is a decision about where limited time goes: which
business unit's results the executives examine first, which costs they ask about, and
which questions they put to the unit leaders. Your answer is a recommendation of a next
action, supported by verified figures on comparable periods, and honest about what the
figures cannot show. It is not a forecast, and it does not claim to know what caused a
change.

## What is in this folder

| File | What it is |
| :--- | :--- |
| `README.md` | This brief |
| `memo.md` | Adaeze Okonkwo's request |
| `data-notes.md` | What the data team and Finance have confirmed |
| `data/finance_case_raw.csv` | The monthly management report by business unit, as Finance produced it, raw |
| `data/finance_correction_2026-09.csv` | One month re-issued by Finance after the report was produced |
| `ai-draft.md` | An assistant's draft of board-pack highlights (Stage 2) |
| `case4_finance_starter.ipynb` | The starter notebook: your working file and submission |
| `templates.md` | The documentation templates the case requires |
| `ai-decision-record.md` | The prompt for your AI decision record |

The columns follow HarborPoint's finance report, defined in `datasets/data-dictionary.md`,
which also defines profit, margin, budget variance, and HarborPoint's fiscal year. Use
the dictionary's definitions; where you need one that is not there, write it in your
business measure record.

**The case data is not the chapters' data.** It is a separate synthetic report built
for this case. It describes the same fictional company and business units, but its
months are its own, so its totals and variances differ from the chapters' files.
Problems of the kinds Chapter 13 taught are present in different places, and at least
one kind of problem the chapters did not show is present too. Apply the method; do not
copy a chapter's figures, repairs, or conclusions.

## What to do

The case has two stages. Complete Stage 1 after Chapter 13 and Stage 2 after Chapter 14.
Both are done in the starter notebook; rename it `case4_finance.ipynb` in your
repository.

**Stage 1 · Periods, repairs, and comparisons (after Chapter 13)**

1. Complete the business question record and a business measure record for every
   financial measure you will use, with its formula, units, and sign convention.
2. Inspect the report (checklist A below): what one row is, its key, and whether the
   key is unique. Parse every period explicitly. Check that each value is possible and
   consistent with the business rules in `data-notes.md`, not only that it is present,
   and check every unit's months for gaps, repeats, and months that are not complete.
3. Repair what the evidence supports, flag every repaired record, leave the raw files
   unchanged, and write the repaired report with a cleaning log whose verifications are
   computed.
4. Complete a period check table, then compare each business unit's revenue, expenses,
   profit, and margin on equivalent periods, with the months behind every figure
   counted.
5. Compute month-over-month and year-over-year changes, budget variances with
   favorable and unfavorable stated in words, and year-to-date totals. Examine
   variances month by month as well as for the period.
6. Draw at least one trend chart by fiscal month, checked against its table, that shows
   missing and incomplete months honestly.

**Stage 2 · Claims, verification, and recommendation (after Chapter 14)**

7. Classify each statement in `ai-draft.md` as supported, contradicted, unsupported, or
   ambiguous, with the verified evidence for each, and name any consequential omission.
8. Answer the board chair's question in the memo with the comparison you consider fair,
   and explain why.
9. Independently verify at least three figures outside pandas (by hand, in a
   spreadsheet, or with the standard library), including one total and one variance.
10. Write a recommendation to Adaeze of 300 to 450 words that keeps findings,
    interpretations, unknowns, and the recommendation apart, proposes actions in
    proportion to the evidence, considers the people each action affects, and states the
    limitations that matter.
11. Complete the AI interaction log and the AI decision record
    (`ai-decision-record.md`), then restart the runtime, run all cells, and publish.

## The verification checklist

Every item below must be visible in your notebook, as code, output, or a record.

**A. Inspect the data.** Identify what each row represents. Review column names and
definitions. Confirm data types. Identify the key and check it. Inspect missing values
and missing periods. Inspect duplicate records and duplicate keys. Identify invalid,
impossible, inconsistent, or unusual values. Confirm the reporting period and whether
each month is complete.

**B. Verify data preparation.** Preserve the original datasets. Parse dates and periods
explicitly. Reconcile rows and totals before and after each change. Document repairs and
the evidence for each. Identify unresolved quality problems.

**C. Verify calculations.** Independently verify at least three figures. Confirm
business measure definitions, units, and sign conventions. Confirm that every comparison
uses equivalent periods. Confirm that grouped totals reconcile to the whole. Check
boundary and exceptional cases.

**D. Verify visualizations.** Compare plotted values with verified summary tables.
Confirm the chart type is appropriate. Confirm titles, axis labels, units, and
categories. Inspect scales. Identify misleading aggregations. Confirm that missing and
incomplete periods are shown as such.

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

Use an AI assistant for at least two consequential tasks, such as proposing how to parse
the periods, writing a budget variance calculation, critiquing your equivalent-period
comparison, or drafting part of the recommendation for you to evaluate. Prompt it with
CRIT (context, role, interview, task), evaluate each suggestion against the data notes,
the data dictionary, and an independent check, and record what you accepted, modified,
or rejected in the AI interaction log. Any assistant you have free access to is
acceptable; no paid subscription or paid API is required. Complete the period check
table and classify the `ai-draft.md` statements without AI assistance. Never paste
credentials or personal data into an assistant; this case contains neither.

## Publishing

Publish only the case files, your notebook, and the outputs your notebook writes. All of
them are synthetic. Never commit a password, token, or key; if one is published by
accident, revoke or rotate it first and clean the repository history afterward.

## How the case is assessed

| Criterion | Weight |
| :--- | ---: |
| Question, measures, and periods | 15% |
| Data preparation | 20% |
| Comparisons and charts | 20% |
| Verification | 25% |
| Recommendation and AI decision record | 20% |
| Total | 100% |

A notebook that runs, uses sophisticated code, or draws attractive charts does not earn
a high grade on that account. The grade rests on whether you understand, explain,
verify, and can defend each figure and decision.

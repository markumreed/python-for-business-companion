# Business Case 2 · Documentation templates

These are the records the case requires, for HarborPoint Retail Group (a fictional
home-goods retailer). The starter notebook contains each one where it belongs; this file
collects them, with a note on what a complete entry contains. Add rows as needed.

## Business question record

| Component | Description |
| :--- | :--- |
| Business question | What is management trying to understand? |
| Stakeholder | Who needs the answer? |
| Decision | What action could follow? |
| Measures | What quantities are relevant? |
| Groups | Which categories should be compared? |
| Time period | What dates are included? |
| Data | What records are available? |
| Limitations | What important information may be missing? |

## Business measure record

| Measure | Business definition | Formula | Units | Denominator | Limitations |
| :--- | :--- | :--- | :--- | :--- | :--- |
| | | | | | |

A complete row names the rows the measure covers and, for a ratio or an average, exactly
what is counted in the denominator: which weeks, and whether weeks with no row count.
State whose figures a measure uses (a platform's attributed conversions are not orders).

## Data-quality assessment

| Issue | Affected records | Evidence | Business implications | Proposed treatment |
| :--- | ---: | :--- | :--- | :--- |
| | | | | |

Evidence is something a reader can check: a count, the rows where the problem occurs,
or the line of output that shows it.

## Data cleaning log

| Cleaning decision | Reason | Records affected | Before | After | Verification |
| :--- | :--- | ---: | ---: | ---: | :--- |
| | | | | | |

Each verification is computed by your program, not typed: a check that would print
something different if the step had gone wrong.

## Calculation verification record

| Measure | Python result | Independently calculated result | Difference | Status |
| :--- | ---: | ---: | ---: | :--- |
| | | | | |

At least three individual records and at least one aggregate total, calculated outside
Python. Say how each independent result was obtained.

## Comparison record

| Groups compared | Measure | Denominator | Observed difference | Interpretation | Limitation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| | | | | | |

## Chart verification record

| Chart | Measure | Source table | Values verified | Label and scale check | Findings |
| :--- | :--- | :--- | :--- | :--- | :--- |
| | | | | | |

## Findings, interpretations, and recommendation

| Kind | Statement | Evidence (verified figure, table, or chart) |
| :--- | :--- | :--- |
| Finding | | |
| Interpretation | | |
| Alternative explanation | | |
| Limitation | | |
| Recommendation | | |

A finding is what the verified data show; an interpretation is what it may mean; a
recommendation is what to do. Keep them in separate rows, and give each interpretation
at least one alternative explanation.

## AI interaction log

| Tool/model | Task | Consequential suggestion | Accepted, modified, or rejected | Supporting evidence |
| :--- | :--- | :--- | :--- | :--- |
| | | | | |

Log the suggestions that could change a figure or a decision, not every exchange. The
supporting evidence is your own check, never a second AI answer.

# Data notes

**From:** Wen Zhao, Data Platform Manager, HarborPoint Retail Group (fictional)
**About:** the two files in `data/`

These are the facts my team and Finance have confirmed about the report. They are
business facts, not instructions: deciding what they mean for the analysis is your job.

**The report.** `finance_case_raw.csv` is the monthly management report by business
unit. It begins with February 2025, the first month of FY2025, and it was produced on
December 11, 2026, from the ledger as it stood that day. Finance reports amounts in
thousands of U.S. dollars. Each row is meant to be one business unit's results for one
month.

**Fiscal year.** HarborPoint's fiscal year starts on February 1 and is named by the
year in which it starts: FY2026 runs from February 2026 to January 2027. Quarters are
fiscal quarters: Q1 is February to April.

**Business units.** Stores are the eight stores. E-commerce is HarborPoint's own
website. The Marketplace, which lets other sellers list products on HarborPoint's
website, launched on May 1, 2026; its figures come from the marketplace settlement
system, which settles each month after the month has closed.

**E-commerce's accounts.** E-commerce's results moved from the web platform's own
accounting system to the company ledger in May 2025.

**Budgets.** Each fiscal year's budget is approved in the January before it starts.
FY2026's budget was entered in the planning system in May 2026; the budgets for
February to April were loaded into the report from the planning spreadsheet.

**The re-issued month.** Finance reopened the stores' September 2026 close on December
14 to book an inventory adjustment, and re-issued that month's row as
`finance_correction_2026-09.csv`.

**What the data do not contain.** Any breakdown of revenue or expenses (cost of goods,
staff, occupancy, shipping, marketing, or the Marketplace's fees and commissions);
results by store, product, or customer; the reasons for any change; plans or targets
other than the budget; and any experiment.

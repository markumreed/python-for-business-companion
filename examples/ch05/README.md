# HarborPoint margin analysis

Gross margin by store and month for HarborPoint Retail Group (a fictional retailer),
computed with one shared, tested set of functions. Maintained by Jordan Ellis.

## Question

What was each store's gross margin for a given month, by the data dictionary's
definition, and which version of this code produced each reported figure?

## Data

- `data/synthetic/sales_export.csv`: the HarborPoint sales export, synthetic course
  data, dataset version 1.0. One row per transaction line.
- Definitions: `data/data-dictionary.md`, section "Business measures". Gross margin is
  (net sales - COGS) / net sales over kept lines, a ratio of sums. Returned lines are
  left out.
- No other data is used. Do not add customer, employee, or credential files.

## Dependencies

Python 3.12 and its standard library only (`csv`, `sys`). No packages to install.

## How to reproduce

1. Download or clone this repository, keeping its folders as they are.
2. In a terminal, change to the folder that holds `riverside_margin.py`.
3. Run `python riverside_margin.py`. In a notebook, restart the runtime and run all
   cells instead.
4. Compare the printed line count and totals with the results table below.

## Files

- `harborpoint_metrics.py`: the shared functions, tested in Chapter 4.
- `riverside_margin.py`: Riverside's March 2026 margin, from a clean start.

## Results

| Figure | Value | Lines | Produced by |
| :--- | :--- | :--- | :--- |
| Riverside (S02), March 2026 | 48.6% | 300 read, 9 returned | permalink to the commit |

## Decisions

- 2026-04-06: Margin is a ratio of sums, never an average of line margins (Adaeze
  Okonkwo, finance).
- 2026-05-11: Reported figures cite a permalink to the commit that produced them.

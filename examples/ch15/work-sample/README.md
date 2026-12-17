# Which categories and stores should the merchandising review discuss first?

A work sample by Jordan Ellis, analyst at HarborPoint Retail Group, a fictional
home-goods retailer. All data are synthetic course data. First written in December
2026 for the January merchandising review; revised in January 2027.

## Findings

- **Categories.** Bedding & Bath earned the most gross profit in 2026, $451.1 thousand
  at a 63.9% margin. Small Appliances had the most net sales, $1,050.2 thousand, but
  kept 25.5% of them as gross profit and ranked fourth of five by gross profit.
- **Every month.** Bedding & Bath led on gross profit in every month from January to
  November, by between $6,902 (November) and $14,426 (September). In the first ten
  days of December its lead over Small Appliances was $162; December was not complete
  when the data were extracted.
- **Canyon Gate.** The store opened on August 15, 2026, and sold $797 per day with
  sales. Over the same dates, the other four standard stores sold between $966 and
  $1,052 per day, so Canyon Gate sold 17.5% to 24.3% less. The data do not show why.

## What changed in the revision

The first version compared Canyon Gate's $797 with the other standard stores' averages
over the whole year ($844 to $907) and described it as close to them. Those averages
include the slow months of January and February, when Canyon Gate was not open, so the
comparison flattered the new store. The revision compares every store over the same
dates. The chart is now sorted by gross profit, the measure the review ranks by, and
every figure in this README is written by a program and checked. Each change is in
`revision-log.md`.

## Data

- `data/clean/sales_export_clean.csv`: transaction lines, January 1 to December 10,
  2026 (dataset v1.0, the course's cleaned export).
- `data/synthetic/stores.csv`: each store's type and opening date.

## Dependencies

Python 3.12 with the packages in `requirements.txt` (pandas 3.1.2, NumPy 2.5.5,
Matplotlib 3.11.2). `verify.py` and `readme_check.py` use the standard library only.

## How to reproduce

From this folder, with the two data files in `data/`:

    pip install -r requirements.txt
    python compare_stores.py
    python categories.py
    python verify.py

In a notebook, run the same files with `%run compare_stores.py` and so on, from a
fresh runtime. The programs write `results/stores.json`, `results/categories.json`,
and `figures/categories_by_gross_profit.png`.

## Files

| File | Purpose |
| :--- | :--- |
| `sales_lines.py` | net sales, cost, and gross profit per line (unchanged) |
| `compare_stores.py` | the original and the revised store comparison |
| `categories.py` | category totals, the monthly leader, the chart and its check |
| `verify.py` | recounts every result without pandas; traces this README's figures |
| `readme_check.py` | names the result behind each money and percentage figure |
| `revision-log.md` | each revision, its reason, and its verification |
| `ai-decision-record.md` | how an AI assistant was used, and what was kept |
| `ai/readme-draft.md` | the assistant's rejected rewrite, kept as a record |

## Verification

`verify.py` recounts all 28 figures in `results/` from the CSV with Python's `csv`
module and `Decimal` arithmetic, sharing no code with the programs that wrote them,
and checks that every money and percentage figure in this README matches a result.
`categories.py` checks that the chart's ten bars equal its table. These checks show
that the programs, the results, and this README agree with the data. They do not show
that the measures are the right ones for the review, or why stores and categories
differ.

## AI use

An AI assistant reviewed a draft of this README in the role of a hiring manager. Its
advice to put the findings first and to say how they were checked was adopted. Its
rewrite was rejected because it added business results that no analysis produced. See
`ai-decision-record.md`.

## Limitations

- Margins and gross profit exclude product P058, which has no unit cost.
- December covers December 1 to 10 only.
- "Per day with sales" counts days with at least one sale, not opening hours.
- The data record what was sold, not why. They cannot say whether Canyon Gate's gap
  reflects a new store's first months, its location, or anything else.

# Revision log

Each row records one revision of the December 2026 analysis. In the published
repository, the last column holds a permalink to the commit that made the change; this
copy names the commit message.

| Original issue | Revision | Reason | Verification evidence | Repository version |
| :--- | :--- | :--- | :--- | :--- |
| Canyon Gate's sales per day (116 days from August 15) were compared with the other standard stores' whole-year averages and called close to them | Compare all five standard stores over the same dates, August 15 to December 10 | Unequal periods: the other stores' averages include January and February, when Canyon Gate was not open | `compare_stores.py` prints both comparisons; `verify.py` recounts all nine store figures with `Decimal` | "Compare standard stores over the same dates" |
| The category chart was sorted by net sales, and its title named the measures but not the finding | Sort by gross profit, draw gross profit in color and net sales in gray, and state the finding in the title | The review ranks categories by gross profit | `categories.py` checks that the ten bars equal the table | "Sort the category chart by gross profit" |
| The README stated figures that no file connected to a program | Programs write every figure to `results/`; `readme_check.py` names the result behind each README figure | A reader could not tell where a figure came from or whether it was current | `verify.py`: every README figure has a source in `results/` | "Write results to JSON and trace README figures" |
| Additional question from Ravi Mehta: does Bedding & Bath lead on gross profit in every month? | `categories.py` adds each month's leader and lead | The yearly total could hide a month in which another category led | `verify.py` recounts each month's lead from the CSV | "Answer the monthly ranking question" |
| An AI assistant's rewrite of the README added business results | Kept its advice on order and verification; rejected the rewrite | Three of its figures had no source, and one matched only by coincidence | `readme_check.py` output for `ai/readme-draft.md` | "Restructure README after AI review" |

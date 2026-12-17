# Final Portfolio Guide

*Python for Business in the Age of AI*, Chapter 15

HarborPoint Retail Group is a fictional home-goods retailer, and every record in the
course data is synthetic. This guide explains what the final portfolio contains, how to
build it, and how it is assessed. Chapter 15 explains why each part matters and works
through a complete example in `examples/ch15/work-sample/`.

## What the portfolio is

The final portfolio is a GitHub repository that shows an employer, or anyone else who
reads it, that you can conduct a trustworthy business investigation. It contains two of
your four completed business cases (Sales, Marketing, Operations, Finance), each
revised, extended with one additional business question, verified again, and
documented, together with an overall README that introduces the work.

It is not an application, a predictive model, or a machine learning system. It is not a
collection of everything you completed. It is a selection of work organized so that a
stranger can check it.

## Choosing two cases

Choose the two cases that will show the most about your judgment, not the two with the
highest grades. A case whose feedback identified real weaknesses can become the
strongest piece in the portfolio, because the revision shows what you learned. Consider
choosing cases from different parts of the book (for example, one with data
preparation and joins, and one with financial periods and claims).

## Repository structure

Use one folder per case, named after the case, with the same structure in each.

```text
your-portfolio/
├── README.md                 the overall README (see below)
├── requirements.txt          the exact package versions your output came from
├── sales-case/               one folder per case, named after the case
│   ├── README.md             the case's question, findings, and how to reproduce
│   ├── case1_sales.ipynb     your notebook (or programs)
│   ├── data/                 the course data files the case uses
│   ├── results/              figures and tables your code writes
│   ├── figures/              charts your code writes
│   ├── revision-log.md
│   └── ai-decision-record.md
└── finance-case/
    └── ...
```

Use relative paths such as `data/finance_case_raw.csv` so that the work runs in a fresh
clone or runtime. Keep raw data files unchanged; write cleaned files and results from
code.

## The ten steps for each case

| Step | What to do | Evidence in the repository |
| :--- | :--- | :--- |
| 1. Review | Reread your submission and the feedback, with the rubric beside you | A list of issues, in your revision log |
| 2. Identify weaknesses | Classify each issue: code, analysis (comparison, period, denominator, join), measure, chart, explanation, documentation | The "Original issue" column of the revision log |
| 3. Correct | Fix each problem in code, not by editing output or data by hand | Commits; revised code |
| 4. Document | Bring the case README up to the standard in Chapter 15 | The case README |
| 5. Improve charts and explanations | Sort charts by the measure the decision uses, state findings in titles, separate findings from interpretations and limitations | Revised charts with read-back checks; revised text |
| 6. Answer the additional question | Answer the question your instructor provides for this case with verified evidence | A section of the case README and the code that answers it |
| 7. Verify again | Recompute the figures your conclusions depend on by an independent route; rerun every check | A verification section or file, with its output |
| 8. Update the AI decision record | Record how AI was used in the revision, including suggestions you rejected | `ai-decision-record.md` |
| 9. Record revisions | One row per revision, linked to the commit that made it | `revision-log.md` |
| 10. Publish | Commit, check that the repository reproduces from a fresh clone, and link evidence with permalinks | The repository itself |

## The additional business question

Your instructor will give you one additional question for each case you choose. Answer
it as you answered the case: state the question, the measure and its denominator, the
period, and the data used; show the code and its output; verify the figures the answer
depends on; and state what the data cannot show. A short, verified, honest answer is
worth more than a long one with charts that no one checked.

## The overall README

The overall README is the first thing a reader sees. Write it for a manager who does
not write code. It must describe:

- **The purpose of the portfolio**: what it demonstrates, in two or three sentences.
- **The business cases included**: for each, the question, the stakeholder, and the
  main finding, with a link to the case folder.
- **Technical competencies demonstrated**: the Python and pandas skills the work shows,
  with a link to an example of each.
- **Analytical competencies demonstrated**: for example, choosing measures and
  denominators, comparing equivalent periods, reconciling joins, classifying claims.
- **AI-assisted analytical practices**: how you used AI, how you checked it, and where
  to find the decision records.
- **Verification procedures**: what you checked, how, and what the checks do not show.
- **Reproduction instructions**: the Python version, `requirements.txt`, and the steps
  to rerun each case from a fresh clone.
- **Known limitations**: what the data and the analysis cannot show.
- **Professional reflection**: what verification changed in your work, and what you do
  differently now. Be specific: name a conclusion that changed and why.

## The revision log

Use the format from Chapter 15 and Appendix H, one row per revision:

| Original issue | Revision | Reason | Verification evidence | Repository version |
| :--- | :--- | :--- | :--- | :--- |

Put a permalink to the commit in the last column. Record errors you found yourself as
well as those in your feedback; they are the strongest evidence in the portfolio.

## The AI decision record

Write 200–300 words for each case, covering the tool (and model, when known), the
business objective, how you applied CRIT, important requests and clarifying questions,
consequential suggestions, the decisions you made, the independent verification you
performed, errors you corrected, suggestions you rejected, and remaining limitations.
The record is assessed on judgment, verification, and accountability, not on the length
of your prompts.

## Verification and reproducibility checklist

- [ ] Each notebook or program runs from a fresh clone or runtime, top to bottom.
- [ ] `requirements.txt` lists the package versions your output came from.
- [ ] Every figure in each README appears in output your code produced.
- [ ] The figures your conclusions depend on are recomputed by an independent route
      (for example, `csv` and `Decimal`), with the output shown.
- [ ] Every chart is checked against the table it draws.
- [ ] Links to evidence are permalinks to commits, not links to a branch.

## Publishing responsibly

- [ ] The repository contains only synthetic, course-provided, or explicitly approved
      public data.
- [ ] No credential appears in any file or commit. If one was ever committed, it has
      been revoked or rotated before the history was cleaned.
- [ ] AI use, and any help from classmates or instructors, is described honestly.
- [ ] No one else's name or comments are published without their permission.
- [ ] No README or record claims a result, saving, or skill your work does not show.
- [ ] The repository is public, and the link opens in a browser where you are not signed in.
- [ ] You have read the commit history, not only the latest files: all of it is public.

## How the portfolio is assessed

The criteria and their weights are in `portfolio-rubric.md`: revisions and
improvements (25%), additional business questions (30%), verification and
reproducibility (20%), README and professional presentation (15%), and AI decision
records and reflection (10%). High grades are not awarded because an analysis runs,
uses sophisticated code, or has attractive charts. They are awarded for understanding,
explaining, verifying, and defending the work. Be ready to explain any decision in your
portfolio without AI.

## Before you submit

1. Clone your repository into a new folder or runtime.
2. Follow your own reproduction instructions exactly.
3. Pick three figures in each case README and find each in your output.
4. Read your revision log against your commits.
5. Read every sentence of each README and ask whether the evidence supports it.

# AI decision record

**Tool and objective.** A general-purpose AI assistant (free tier), used on January 18,
2027, to review the README of this work sample as a hiring manager would.

**Prompt.** "Act as a hiring manager for an entry-level business analyst role. Here is
the README of a work sample [pasted]. Tell me what would make you trust or distrust the
analysis, and suggest improvements. Do not add findings that are not in the README."

**Accepted.** Put the findings first, since a reviewer may read only the first screen.
Say how each figure was checked, not only that it was.

**Modified.** The assistant suggested a section on business impact. I wrote a section
on what changed in the revision instead, because the analysis supports findings, not
claims about results that followed from them.

**Rejected.** The assistant's rewrite (kept in `ai/readme-draft.md`) despite the
instruction not to add findings. It claimed a gross profit increase, an amount of
additional profit, and a time saving that no analysis produced; called the work a
"production-ready pipeline" and listed machine learning, which it does not use; called
Bedding & Bath "the most profitable category" with a 64% margin, although Home Decor's
margin is higher; and said Canyon Gate's management should be reviewed, a judgment
about people that the data cannot support. It also suggested removing the account of
the original error, which I kept: the revision is the evidence of my checking.

**Verification.** `readme_check.py` found no source for three of the draft's seven
figures and showed that its 12% matched only unrelated results. `verify.py` recounts
every figure in this README.

**Limitations.** The checks match numbers, not meaning; I read every sentence against
the output myself.

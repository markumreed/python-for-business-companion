# Python for Business in the Age of AI: companion materials

These are the student materials for *Python for Business in the Age of AI*. HarborPoint
Retail Group, its people, and all of its data are fictional; the records are synthetic.

The book is free to read and download, as a PDF or an EPUB, from its own repository:
[python-for-business](https://github.com/markumreed/python-for-business).

| Folder | What it holds |
| :--- | :--- |
| `datasets/` | The data files and `data-dictionary.md` (read it first) |
| `notebooks/labs/` | The fourteen lab notebooks |
| `notebooks/defective-examples/` | Notebooks with intentional errors, for debugging |
| `cases/` | The four business cases: memo, data notes, starter notebook, templates |
| `examples/` | Every example program in the book, by chapter and appendix |
| `figures/` | The charts the example programs draw |
| `templates/` | The documentation templates (Appendix H) |
| `portfolio/` | The portfolio guide and its rubric |

## Getting started

The examples were run with Python 3.12 and the package versions in `requirements.txt`.
On your own computer, create a virtual environment and run
`python -m pip install -r requirements.txt`. In Google Colab, Appendix D of the book
shows how to copy `datasets/` into the notebook's runtime and install a stated version.

Run an example from its own folder (for example, `cd examples/ch06`, then
`python inspect_export.py`): each chapter folder reaches the data through a link named
`data` that points to `datasets/`. Programs write their results to `output/` folders,
which are not part of the repository.

On Windows, Git may check the `data` and `figures` links out as small text files. If
`examples/ch06/data` is a file rather than a folder, see "Setting up" in the book's
Companion Resource Guide: run the examples in Colab, or clone again with
`git clone -c core.symlinks=true https://github.com/markumreed/python-for-business-companion`.
The labs and cases use no links.

## Using these materials

Publish only synthetic, course-provided, or explicitly approved public data. Never
commit a password, token, or other credential; if one is published by accident, revoke
or rotate it first (Appendix D).

## License

Copyright (c) 2026 Markum Reed.

- **Code**, including the code in the notebooks: the MIT License (`LICENSE-CODE`).
- **Everything else**, including the datasets, text, and figures: the Creative Commons
  Attribution 4.0 International License, CC BY 4.0 (`LICENSE`). You may share and adapt
  it for any purpose if you credit the author, link to the license, and say whether you
  changed anything.

Suggested credit: Reed, M. (2026). *Python for Business in the Age of AI*. Licensed
under CC BY 4.0. <https://github.com/markumreed/python-for-business-companion>

Quotations from other works, product names, and trademarks belong to their owners and
are not covered.

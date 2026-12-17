"""Appendix I (optional): run a notebook from top to bottom outside the browser.

This is what "restart and run all" means, done by a program: a fresh kernel runs every
cell in order, and the run stops at the first cell that raises an error.
"""

import os

import nbformat
from nbclient import NotebookClient

notebook = nbformat.v4.new_notebook()
notebook.cells = [
    nbformat.v4.new_code_cell("price = 19.99\nquantity = 3"),
    nbformat.v4.new_code_cell("print(round(price * quantity, 2))"),
]
NotebookClient(notebook, timeout=60, kernel_name="python3").execute()
os.makedirs("output", exist_ok=True)
print(notebook.cells[1].outputs[0]["text"], end="")
nbformat.write(notebook, "output/executed.ipynb")
print("Saved output/executed.ipynb with", len(notebook.cells), "executed cells")

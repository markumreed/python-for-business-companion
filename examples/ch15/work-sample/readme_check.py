"""Find the result behind each money and percentage figure in a Markdown file.

A figure is a word that starts with "$" or ends with "%". Its sources are the results
whose values, rounded to the figure's own decimal places, equal it. A figure with no
source is a question to answer, not proof of an error: it may be right but written in
other units. A figure with a source may still be misused: read the source's name.
"""

import json
import os


def figures_in(text: str) -> list[str]:
    """Return the money and percentage figures in a text, as written."""
    found = []
    for word in text.split():
        word = word.strip("()*,.;:")
        if word.startswith("$") or word.endswith("%"):
            found.append(word)
    return found


def sources(figure: str, results: dict[str, float]) -> list[str]:
    """The names of the results that, rounded as the figure is written, equal it."""
    digits = figure.strip("$%").replace(",", "")
    try:
        written = float(digits)
    except ValueError:  # "$966–$1,052" or "$X": not a single number
        return []
    places = len(digits.split(".")[1]) if "." in digits else 0
    return [
        name
        for name, value in results.items()
        if round(abs(value), places) == abs(written)
    ]


def load_results(folder: str = "results") -> dict[str, float]:
    """Every named value in every JSON file of the results folder."""
    results = {}
    for name in sorted(os.listdir(folder)):
        if name.endswith(".json"):
            with open(os.path.join(folder, name), encoding="utf-8") as file:
                results.update(json.load(file))
    return results


if __name__ == "__main__":  # run as a program, not when imported by verify.py
    results = load_results()
    for path in ["README.md", "ai/readme-draft.md"]:
        with open(path, encoding="utf-8") as file:
            figures = figures_in(file.read())
        print(f"{path}: {len(figures)} figures")
        for figure in figures:
            found = ", ".join(sources(figure, results)) or "NO SOURCE"
            print(f"  {figure:>10}  <-  {found}")

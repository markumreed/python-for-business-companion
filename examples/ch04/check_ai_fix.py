"""Known-input checks for two versions of on_time_rate: the AI's fix and the shared one.

The expected results were written down before either function was run.
"""

from harborpoint_metrics import format_rate, on_time_rate


def ai_on_time_rate(on_time, delivered):
    """The assistant's fix (illustrative AI response, constructed for teaching)."""
    try:
        return on_time / delivered
    except ZeroDivisionError:
        return 0.0


def outcome(rate_function, on_time, delivered):
    """Return what a rate function gives for one case, as text."""
    try:
        return format_rate(rate_function(on_time, delivered))
    except ValueError:
        return "ValueError"


cases = [  # (case, on time, delivered, expected)
    ("9 of 10 on time", 9, 10, "90.0%"),
    ("all 10 on time", 10, 10, "100.0%"),
    ("all 10 late", 0, 10, "0.0%"),
    ("nothing delivered yet", 0, 0, "n/a"),
    ("11 on time of 10 delivered", 11, 10, "ValueError"),
]
ai_matches, shared_matches = 0, 0
print(f"{'Case':<28}{'Expected':>11}{'AI fix':>11}{'Shared':>11}")
for case, on_time, delivered, expected in cases:
    ai = outcome(ai_on_time_rate, on_time, delivered)
    shared = outcome(on_time_rate, on_time, delivered)
    if ai == expected:
        ai_matches += 1
    if shared == expected:
        shared_matches += 1
    print(f"{case:<28}{expected:>11}{ai:>11}{shared:>11}")
print("Expected results matched: AI fix", ai_matches, "| shared", shared_matches)

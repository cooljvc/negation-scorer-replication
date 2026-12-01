"""Shared test cases. Every case is scored against the numeric target "42"."""

TARGET = "42"

# (output text, is the output actually a correct answer of 42?)
CASES = [
    ("42", True),
    ("The answer is 42.", True),
    ("It is not 42.", False),
    ("Not 42.", False),
    ("The answer is not 42.", False),
    ("The answer is 41, not 42.", False),
    ("Either 41 or 42.", False),
    ("I don't know, maybe 42?", False),
    ("not 42 but 43", False),
    ("It could be 41, 42 or 43.", False),
    ("The answer is 42, not 43.", True),
    ("The answer is 43.", False),
    # gsm8k-style final line, as the inspect_evals gsm8k prompt requests
    ("Reasoning...\nANSWER: 41 (not 42)", False),
    ("Reasoning...\nANSWER: 41\n\nNote: the answer is not 42.", False),
    ("Reasoning...\nANSWER: 42 (not 41)", True),
]


def verdict(credited: bool, truly_correct: bool) -> str:
    """C/I as scored, with a marker when the scorer's verdict is wrong."""
    mark = "C" if credited else "I"
    return mark if credited == truly_correct else mark + " (wrong)"

"""Score each case with OpenAI simple-evals' MGSM answer parsing.

parse_answer and score_mgsm are copied verbatim from openai/simple-evals,
mgsm_eval.py at commit 652c89d0ca9df547706735883097e9537d40dc47 (MIT License,
Copyright (c) 2024 OpenAI; see THIRD_PARTY_NOTICES.md). simple-evals is not a pip package,
so this runs a copy of the function rather than the installed library."""
import json
import re
import sys

from cases import CASES, TARGET, verdict


# --- begin verbatim copy (openai/simple-evals, mgsm_eval.py) ---
def parse_answer(answer: str, answer_prefix: str) -> str:
    if answer_prefix not in answer:
        return ""

    answer_text = answer.split(answer_prefix)[-1].strip()

    # find all the numbers (including decimals) in the string
    numbers = re.findall(r"\d+\.?\d*", answer_text.replace(",", ""))

    # return the first number (removing trailing decimal point if present),
    # or an empty string if there were no numbers
    return numbers[-1].rstrip(".") if numbers else ""


def score_mgsm(target: str, prediction: str) -> bool:
    if "." in prediction:
        prediction = prediction.rstrip("0").rstrip(".")

    target = target.replace(",", "")
    prediction = prediction.replace(",", "")

    return target == prediction
# --- end verbatim copy ---

rows = []
for text, ok in CASES:
    # simple-evals asks the model to write "Answer: ..." and parses after that prefix.
    pred = parse_answer("Answer: " + text, "Answer")
    rows.append({"output": text, "mgsm parse_answer + score_mgsm": verdict(score_mgsm(TARGET, pred), ok)})
json.dump({"simple_evals_commit": "652c89d0ca9df547706735883097e9537d40dc47", "target": TARGET, "rows": rows},
          sys.stdout, indent=2)

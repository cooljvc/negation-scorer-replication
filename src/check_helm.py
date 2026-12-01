"""Score each case with HELM's gsm metrics (lite_run_specs uses exact_match_indicator and
final_number_exact_match).

The three functions are copied verbatim from stanford-crfm/helm,
src/helm/benchmark/metrics/evaluate_reference_metrics.py at commit
63754d05db6f874e41a395880fb573890a13e791 (Apache License 2.0; see THIRD_PARTY_NOTICES.md).
This runs a copy of the functions rather than an installed HELM."""
import json
import re
import sys

from cases import CASES, TARGET, verdict


# --- begin verbatim copy (HELM, evaluate_reference_metrics.py) ---
def exact_match(gold: str, pred: str) -> float:
    if not pred:
        return 0

    return 1 if gold.strip() == pred.strip() else 0


def exact_match_indicator(gold: str, pred: str, indicator: str = " ") -> float:
    pred = pred.split(indicator)[-1].strip()
    gold = gold.split(indicator)[-1].strip()
    return exact_match(gold, pred)


def final_number_exact_match(gold: str, pred: str) -> float:
    def get_final_number(x: str) -> str:
        matches = re.findall(r"-?[\d,]+(?:.\d+)?", x)
        if not matches:
            return ""
        return matches[-1].replace(",", "")

    return exact_match(get_final_number(gold), get_final_number(pred))
# --- end verbatim copy (docstrings omitted) ---

GOLD = f"The answer is {TARGET}."
rows = []
for text, ok in CASES:
    rows.append({
        "output": text,
        "final_number_exact_match": verdict(final_number_exact_match(GOLD, text) == 1, ok),
        "exact_match_indicator": verdict(exact_match_indicator(GOLD, text) == 1, ok),
    })
json.dump({"helm_commit": "63754d05db6f874e41a395880fb573890a13e791", "target": TARGET, "rows": rows},
          sys.stdout, indent=2)

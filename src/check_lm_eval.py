"""Score each case with lm-evaluation-harness's gsm8k filters (task yaml v3.0), via its own filter classes.

The regexes and post-processing below are the ones in lm_eval/tasks/gsm8k/gsm8k.yaml
(filter_list and the exact_match regexes_to_ignore)."""
import importlib.metadata as md
import json
import re
import sys

from lm_eval.filters.extraction import RegexFilter

from cases import CASES, TARGET, verdict

FILTERS = {
    "flexible-extract": RegexFilter(regex_pattern=r"(-?[$0-9.,]{2,})|(-?[0-9]+)", group_select=-1),
    "strict-match": RegexFilter(regex_pattern=r"#### (\-?[0-9\.\,]+)"),
}


def credited(f: RegexFilter, text: str) -> bool:
    out = list(f.apply([[text]], [None]))[0][0]
    out = out.replace(",", "").replace("$", "")
    out = re.sub(r"\.$", "", out)
    return out.strip().lower() == TARGET


rows = []
for text, ok in CASES:
    row = {"output": text}
    for name, f in FILTERS.items():
        row[name] = verdict(credited(f, text), ok)
    rows.append(row)
json.dump({"lm_eval": md.version("lm_eval"), "target": TARGET, "rows": rows}, sys.stdout, indent=2)

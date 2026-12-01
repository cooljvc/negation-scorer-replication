"""Score each case with lighteval's gsm8k metric (Metrics.expr_gold_metric), via its own code."""
import importlib.metadata as md
import json
import sys

from lighteval.metrics.metrics import Metrics
from lighteval.models.model_output import ModelResponse
from lighteval.tasks.requests import Doc

from cases import CASES, TARGET, verdict

metric = Metrics.expr_gold_metric
fn = metric.value.sample_level_fn if hasattr(metric, "value") else metric.sample_level_fn

rows = []
for text, ok in CASES:
    doc = Doc(query="q", choices=[" " + TARGET], gold_index=0, task_name="gsm8k")
    r = fn.compute(doc=doc, model_response=ModelResponse(text=[text]))
    rows.append({"output": text, "expr_gold_metric": verdict(r == 1, ok)})
json.dump({"lighteval": md.version("lighteval"), "target": TARGET, "rows": rows}, sys.stdout, indent=2)

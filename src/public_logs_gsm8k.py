"""How often would last-number extraction change a score on real model outputs?

Reads the public GSM8K per-sample details of the (archived) Open LLM Leaderboard v1
for a fixed list of models: 5-shot lm-evaluation-harness generations, 1,319 test items each.

For every output it compares:
  - the stated answer: the first number after "####" or "The answer is"
  - the last number in the output (what last-number extractors score)
and counts the cases where the last number equals the gold answer while the stated
answer is a different number (a false credit), and the reverse (a false miss).
It also counts outputs containing "not <number>".

Limits: these are 2023-24 lm-eval runs with short, few-shot generations. They are not
inspect_ai logs, and they say nothing about long reasoning-model outputs."""
import io
import json
import re
import sys
import urllib.parse
import urllib.request

import pandas as pd

MODELS = [
    "meta-llama__Meta-Llama-3-8B-Instruct",
    "01-ai__Yi-34B-Chat",
    "deepseek-ai__deepseek-llm-67b-chat",
    "meta-llama__Llama-2-7b-chat-hf",
    "mistralai__Mistral-7B-Instruct-v0.2",
    "meta-llama__Llama-2-70b-chat-hf",
    "HuggingFaceH4__zephyr-7b-beta",
    "Qwen__Qwen-72B",
]
NUM = r"-?\d+(?:\.\d+)?"
NEG = re.compile(r"\bnot\s+\$?-?\d")


def clean(t: str) -> str:
    return t.replace(",", "").replace("$", "")


def norm(x):
    if x is None:
        return None
    try:
        f = float(x)
    except ValueError:
        return None
    return str(int(f)) if f == int(f) else str(f)


def last_number(t):
    m = re.findall(NUM, clean(t))
    return norm(m[-1]) if m else None


def stated(t):
    m = re.findall(r"(?:####|[Tt]he answer is)\s*(" + NUM + ")", clean(t))
    return norm(m[0]) if m else None


def first_text(v) -> str:
    if isinstance(v, str):
        return v
    v = list(v)
    return str(v[0]) if v else ""


def gold_of(row) -> str:
    for k in ("answer", "choices", "gold"):
        if k in row.index:
            g = first_text(row[k])
            if g.strip():
                return last_number(g.split("####")[-1]) or ""
    return ""


# Some details files carry no gold answer, so gold is joined from the GSM8K test split by question text.
GSM8K_TEST = ("https://huggingface.co/datasets/openai/gsm8k/resolve/refs%2Fconvert%2Fparquet/"
              "main/test/0000.parquet")
_test = pd.read_parquet(io.BytesIO(urllib.request.urlopen(GSM8K_TEST).read()))
GOLD_BY_QUESTION = {q.strip(): last_number(a.split("####")[-1]) for q, a in zip(_test["question"], _test["answer"])}

results = []
for model in MODELS:
    repo = f"open-llm-leaderboard-old/details_{model}"
    tree = json.load(urllib.request.urlopen(f"https://huggingface.co/api/datasets/{repo}/tree/main?recursive=true"))
    files = sorted(x["path"] for x in tree if "gsm8k" in x["path"] and x["path"].endswith(".parquet"))
    path = files[-1]
    url = f"https://huggingface.co/datasets/{repo}/resolve/main/" + urllib.parse.quote(path)
    df = pd.read_parquet(io.BytesIO(urllib.request.urlopen(url).read()))
    n = len(df)
    no_gold = with_stated = false_credit = false_miss = negations = 0
    for _, row in df.iterrows():
        out = first_text(row["predictions"]).split("Question:")[0]
        g = gold_of(row) or GOLD_BY_QUESTION.get(str(row.get("example", "")).strip(), "")
        s, last = stated(out), last_number(out)
        if NEG.search(out):
            negations += 1
        if s is not None:
            with_stated += 1
        if not g:
            no_gold += 1
            continue
        if s is not None:
            if last == g and s != g:
                false_credit += 1
            if s == g and last != g:
                false_miss += 1
    results.append({"model": model, "file": path, "n": n, "no_gold_parsed": no_gold,
                    "outputs_with_stated_answer": with_stated, "false_credit": false_credit,
                    "false_miss": false_miss, "outputs_with_not_number": negations})
json.dump({"source": "huggingface.co/datasets/open-llm-leaderboard-old", "results": results,
           "total_outputs": sum(r["n"] for r in results)}, sys.stdout, indent=2)

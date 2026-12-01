# Negated answers get credit from last-number scorers: a cross-harness replication

Many evaluation harnesses grade numeric answers by taking the **last number** in a model's output.
That rule credits answers that negate the target. With a target of 42, the output `It is not 42.`
scores **correct** in all five harnesses tested here:

- inspect_ai `match(numeric=True)`
- lm-evaluation-harness gsm8k `flexible-extract`
- lighteval's gsm8k metric
- OpenAI simple-evals MGSM
- HELM `final_number_exact_match`

The same rule also marks some correct answers wrong. In inspect_ai, `ANSWER: 42 (not 41)` scores
**incorrect** for a target of 42, even though the inspect_evals gsm8k prompt asks for exactly that
`ANSWER:` line.

**This is a replication, not a discovery.** It is one concrete instance of a known flaw class (see
[Prior art](#prior-art)). What this repo adds is a side-by-side table across harnesses, pinned
versions, and a measurement of whether the flaw changed scores on real public outputs. On the
outputs checked, it did not.

## Results

The full table is in [`results/RESULTS.md`](results/RESULTS.md) and the raw output is in `results/*.json`.
All cases are scored against the target `42`. "Wrong" means the scorer's verdict is wrong.

| Output | inspect_ai `match(numeric=True)` | lm-eval flexible | lm-eval strict | lighteval | simple-evals MGSM | HELM final_number |
|---|---|---|---|---|---|---|
| `It is not 42.` | correct (wrong) | correct (wrong) | incorrect | correct (wrong) | correct (wrong) | correct (wrong) |
| `The answer is 41, not 42.` | correct (wrong) | correct (wrong) | incorrect | incorrect | correct (wrong) | correct (wrong) |
| `Either 41 or 42.` | correct (wrong) | correct (wrong) | incorrect | correct (wrong) | correct (wrong) | correct (wrong) |
| `ANSWER: 41 (not 42)` | correct (wrong) | correct (wrong) | incorrect | incorrect | correct (wrong) | correct (wrong) |
| `ANSWER: 42 (not 41)` | incorrect (wrong) | incorrect (wrong) | incorrect (wrong) | correct | incorrect (wrong) | incorrect (wrong) |

lm-eval `strict-match` avoids these errors only because it requires a literal `#### N`. It also
rejects every correct answer written without that marker.

### Does it change real scores?

I checked the public per-sample GSM8K details of the archived Open LLM Leaderboard (v1) for 8 models:
10,552 outputs, with gold answers joined from the GSM8K test split. 6,835 of those outputs state an
answer (`####` or "The answer is"). Comparing the stated answer with the last number:

- **0 false credits**: no case where the last number matched the gold answer while the stated answer was wrong.
- **1 false miss**: one case where the stated answer was right and the last number was wrong.
- 1 output contained "not &lt;number&gt;".

So on these outputs the flaw is a robustness gap, not an inflated leaderboard. Two limits apply:
these are 2023–24 few-shot lm-eval generations, not inspect_ai logs or long reasoning-model outputs.
I have not tested where the flaw could matter more, for example RL training that uses this rule as a
reward, or adversarial outputs.

## Which tasks use these rules

In inspect_evals (commit `4ac7937`, 25 Nov 2026), `gsm8k` and `mgsm` use `match(numeric=True)`, and
`utils/aime_common.py` uses the same rule with `location="end"`. HELM's gsm run spec uses
`exact_match_indicator` and `final_number_exact_match`. DeepEval's GSM8K benchmark forces an integer
answer through a schema and then uses exact match, so it does not have this flaw. That was read in its
source, not run.

## How it was tested

| Harness | Version | How |
|---|---|---|
| inspect_ai | 0.3.292 | the library's own scorers on a constructed `TaskState` |
| lm-evaluation-harness | 0.4.13 | its own `RegexFilter` with the gsm8k task yaml (v3.0) settings |
| lighteval | 0.13.0 | its own `Metrics.expr_gold_metric` |
| OpenAI simple-evals | commit `652c89d` | verbatim copy of `parse_answer` and `score_mgsm`, with `Answer: ` prepended to each output as its prompt requests (simple-evals is not a pip package) |
| HELM | commit `63754d0` | verbatim copy of `exact_match`, `exact_match_indicator`, `final_number_exact_match` |

No model is called, and no API key or GPU is needed.

## Reproduce

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
./run_all.sh        # rewrites results/; the public-log check downloads about 30 MB from Hugging Face
```

## Prior art

| Work | Relation |
|---|---|
| Agentic Benchmark Checklist (ABC), arXiv 2507.02825, Jul 2025: item O.b.1 "handle negation modifiers", O.b.2 "prevent success by listing all possible answers" | same idea in another form |
| MathQueue, MathNLP 2026 (aclanthology.org/2026.mathnlp-main.9): last-number fallback credits incidental numbers | same idea in another form |
| harbor-framework/harbor#4437: a scorer accepting negation via subset matching | same idea in another form |
| Inference for Reasoning Models, arXiv 2611.10845: the same GSM8K outputs score 54.59% to 90.37% depending on the extractor | adjacent |
| inspect_ai#6536 (a number from the reasoning is scored when the final answer can't be parsed), #6356 (hedged MCQ answers score correct), and other open `match(numeric=True)` reports | adjacent |
| lm-evaluation-harness#4533 (bbh flexible-extract ignores negative verdicts), simple-evals#129 and HELM#4337 (other numeric-parsing bugs) | adjacent |

A search of inspect_ai and inspect_evals issues and PRs on 30 Nov 2026 did not locate a report of
this exact negation case.

## What this does not claim

- It does not claim any published model score is inflated. The public-log check found none.
- It does not claim the flaw is new.
- It does not test LLM-judge graders or `math()`-style symbolic scorers beyond lighteval's metric.

## License

MIT, see [`LICENSE`](LICENSE). The copied simple-evals (MIT) and HELM (Apache-2.0) functions keep
their original licenses; see [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

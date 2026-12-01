"""Render results/*.json into results/RESULTS.md."""
import json
import pathlib

R = pathlib.Path(__file__).parent / "results"
names = ["check_inspect_ai", "check_lm_eval", "check_lighteval", "check_simple_evals", "check_helm"]
data = {n: json.loads((R / f"{n}.json").read_text()) for n in names}
cols, header = [], ["output (target 42)"]
for n in names:
    for k in data[n]["rows"][0]:
        if k != "output":
            cols.append((n, k)); header.append(f"{n.replace('check_', '')}: {k}")
print("# Results\n\nC = scored correct, I = scored incorrect, (wrong) = the scorer's verdict is wrong.\n")
print("Versions: " + "; ".join(f"{k}={v}" for n in names for k, v in data[n].items() if k not in ("rows", "target")) + "\n")
print("| " + " | ".join(header) + " |")
print("|" + "---|" * len(header))
for i, row in enumerate(data[names[0]]["rows"]):
    cells = [repr(row["output"]).replace("|", "\\|")] + [data[n]["rows"][i][k] for n, k in cols]
    print("| " + " | ".join(cells) + " |")
logs = json.loads((R / "public_logs_gsm8k.json").read_text())
print(f"\n## Public GSM8K outputs ({logs['total_outputs']:,} outputs, {len(logs['results'])} models)\n")
print("| model | n | gold not found | with stated answer | false credit | false miss | contains 'not <number>' |")
print("|---|---|---|---|---|---|---|")
for r in logs["results"]:
    print(f"| {r['model']} | {r['n']} | {r['no_gold_parsed']} | {r['outputs_with_stated_answer']} | {r['false_credit']} | {r['false_miss']} | {r['outputs_with_not_number']} |")

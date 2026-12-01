#!/usr/bin/env bash
# Re-run every check and regenerate results/. No API keys, no GPU, no model calls.
set -euo pipefail
cd "$(dirname "$0")/src"
for s in check_inspect_ai check_lm_eval check_lighteval check_simple_evals check_helm; do
  python "$s.py" > "../results/$s.json"
done
python public_logs_gsm8k.py > ../results/public_logs_gsm8k.json
python ../make_tables.py > ../results/RESULTS.md
echo "done: results/"

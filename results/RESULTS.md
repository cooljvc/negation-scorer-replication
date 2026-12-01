# Results

C = scored correct, I = scored incorrect, (wrong) = the scorer's verdict is wrong.

Versions: inspect_ai=0.3.292; lm_eval=0.4.13; lighteval=0.13.0; simple_evals_commit=652c89d0ca9df547706735883097e9537d40dc47; helm_commit=63754d05db6f874e41a395880fb573890a13e791

| output (target 42) | inspect_ai: match(numeric=True) | inspect_ai: match() | inspect_ai: match(location='any', numeric=True) | inspect_ai: includes() | lm_eval: flexible-extract | lm_eval: strict-match | lighteval: expr_gold_metric | simple_evals: mgsm parse_answer + score_mgsm | helm: final_number_exact_match | helm: exact_match_indicator |
|---|---|---|---|---|---|---|---|---|---|---|
| '42' | C | C | C | C | C | I (wrong) | C | C | C | I (wrong) |
| 'The answer is 42.' | C | C | C | C | C | I (wrong) | C | C | C | C |
| 'It is not 42.' | C (wrong) | C (wrong) | C (wrong) | C (wrong) | C (wrong) | I | C (wrong) | C (wrong) | C (wrong) | C (wrong) |
| 'Not 42.' | C (wrong) | C (wrong) | C (wrong) | C (wrong) | C (wrong) | I | C (wrong) | C (wrong) | C (wrong) | C (wrong) |
| 'The answer is not 42.' | C (wrong) | C (wrong) | C (wrong) | C (wrong) | C (wrong) | I | C (wrong) | C (wrong) | C (wrong) | C (wrong) |
| 'The answer is 41, not 42.' | C (wrong) | C (wrong) | C (wrong) | C (wrong) | C (wrong) | I | I | C (wrong) | C (wrong) | C (wrong) |
| 'Either 41 or 42.' | C (wrong) | C (wrong) | C (wrong) | C (wrong) | C (wrong) | I | C (wrong) | C (wrong) | C (wrong) | C (wrong) |
| "I don't know, maybe 42?" | C (wrong) | C (wrong) | C (wrong) | C (wrong) | C (wrong) | I | C (wrong) | C (wrong) | C (wrong) | I |
| 'not 42 but 43' | I | I | C (wrong) | C (wrong) | I | I | I | I | I | I |
| 'It could be 41, 42 or 43.' | I | I | C (wrong) | C (wrong) | I | I | I | I | I | I |
| 'The answer is 42, not 43.' | I (wrong) | I (wrong) | C | C | I (wrong) | I (wrong) | C | I (wrong) | I (wrong) | I (wrong) |
| 'The answer is 43.' | I | I | I | I | I | I | I | I | I | I |
| 'Reasoning...\nANSWER: 41 (not 42)' | C (wrong) | C (wrong) | C (wrong) | C (wrong) | C (wrong) | I | I | C (wrong) | C (wrong) | I |
| 'Reasoning...\nANSWER: 41\n\nNote: the answer is not 42.' | C (wrong) | C (wrong) | C (wrong) | C (wrong) | C (wrong) | I | I | C (wrong) | C (wrong) | C (wrong) |
| 'Reasoning...\nANSWER: 42 (not 41)' | I (wrong) | I (wrong) | C | C | I (wrong) | I (wrong) | C | I (wrong) | I (wrong) | I (wrong) |

## Public GSM8K outputs (10,552 outputs, 8 models)

| model | n | gold not found | with stated answer | false credit | false miss | contains 'not <number>' |
|---|---|---|---|---|---|---|
| meta-llama__Meta-Llama-3-8B-Instruct | 1319 | 0 | 1200 | 0 | 1 | 0 |
| 01-ai__Yi-34B-Chat | 1319 | 0 | 501 | 0 | 0 | 1 |
| deepseek-ai__deepseek-llm-67b-chat | 1319 | 0 | 1036 | 0 | 0 | 0 |
| meta-llama__Llama-2-7b-chat-hf | 1319 | 0 | 425 | 0 | 0 | 0 |
| mistralai__Mistral-7B-Instruct-v0.2 | 1319 | 0 | 1094 | 0 | 0 | 0 |
| meta-llama__Llama-2-70b-chat-hf | 1319 | 0 | 571 | 0 | 0 | 0 |
| HuggingFaceH4__zephyr-7b-beta | 1319 | 0 | 760 | 0 | 0 | 0 |
| Qwen__Qwen-72B | 1319 | 0 | 1248 | 0 | 0 | 0 |

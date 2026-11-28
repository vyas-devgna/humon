# Gen II benchmark (Humon 4.0)

This is an independent evaluation of Humon 3.0 against the new 4.0 candidate. It uses human-written reference passages instead of synthetic briefs.

- [RESULTS.md](RESULTS.md): design, measured results, decision, open questions
- [AUDIT.md](AUDIT.md): audit of the 3.0 evaluation
- [literature-review.md](literature-review.md): 47-work evidence table, compiled by Codex with web search. [URL check](literature-url-status.txt): 41/47 links returned 200; the rest are publisher blocks or dead mirrors.

## Contents

| Path | What it is |
|---|---|
| `cases-manifest.json` | 16 cases: source ID (arXiv or PMC), licence (all CC BY), field, section, length, split |
| `prompts/` | Gen II arms `candA`–`candD` and `lite`. `candD` is the 4.0.0 skill body (frozen hash in `candD.frozen.sha256`). The baseline arms (Unaveraged 2.0, Unaveraged Academic, Humanizer, Humon 3.0) are listed by hash only. |
| `runs/r1`–`r3` | Development rounds (4 cases) |
| `runs/h1` | GPT-6.1 holdout (12 cases × 7 arms) |
| `runs/q1` | Qwen3-4B holdout (12 cases × 4 arms) |
| `runs/*/<arm>/tasks.json` | Exact task text and fact-sheet notes given to the generator |
| `runs/*/<arm>/outputs.json` | Generated passages |
| `runs/*/scores.csv` | Detector scores and stylometrics. Human rows are included as scores only, without text. |
| `runs/*/judge/` | Blinding keys and fidelity, pairwise and ranking verdicts |

Human source texts are not redistributed. They are CC BY works by their original authors; fetch them from arXiv (OAI-PMH, 2017) and Europe PMC with `fetch_arxiv.py` and `fetch_epmc.py`, then run `build_cases.py` and `fixsplit.py`.

## Reproduce

```sh
# 1. Rebuild human cases (network)
python3 -I fetch_arxiv.py raw-arxiv/pool.json
python3 -I fetch_epmc.py raw-epmc/pool.json
python3 -I build_cases.py && python3 -I fixsplit.py   # writes cases-human.json

# 2. Fact sheets: codex exec with extract-prompt.md writes factsheets.json.
#    The sheets used are embedded in runs/*/<arm>/tasks.json.

# 3. Generate (GPT via Codex, one batch per arm)
LEN=about ./gen.sh candD holdout h1

# 4. Judge (blinded pairwise per arm + fidelity), rank, unblind
./judge2.sh runs/h1 raw humon3 candD
python3 -I make_rank.py runs/h1 raw humon3 candD
python3 -I unblind.py runs/h1 && python3 -I rankres.py runs/h1 && python3 -I paired.py runs/h1

# 5. Detectors (local, offline after first download)
python score2.py runs/h1/scores.csv runs/h1
python3 -I summ.py runs/h1/scores.csv && python3 -I closer.py runs/h1
```

`score2.py` needs `torch` and `transformers`, plus the pinned checkpoints `desklib/ai-text-detector-v1.01@5fdea974` and `fakespot-ai/roberta-base-ai-text-detection-v1@f9cdb14d`. For the local Qwen run, start `llama-server` with `Qwen3-4B-Instruct-2507-Q4_K_M.gguf` on port 43861, then run `gen_local.py ARM holdout q1`. Codex generations are new samples, so expect run-to-run variation; the published outputs are the reference.

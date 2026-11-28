# Contributing

Share a minimal example and describe the writing task, the evidence available to the model, and what changed in the output. Use synthetic, public-domain, or authorized excerpts. Remove identifying or confidential material from issues and pull requests.

Useful reports include a dropped limitation, a changed number, misplaced citation, unsupported inference, or a revision that exceeds the requested scope. Include the model and host version when available. For detector results, identify the checkpoint or tool version, the threshold, and whether the number is a score, a text fraction, or a binary label.

Keep runtime changes in [`humon/SKILL.md`](humon/SKILL.md). Keep examples, evaluation data, and support scripts outside that directory. If a change affects fidelity or writing behavior, include a small before-and-after case and indicate which related cases you checked. For a change to reported measurements, include the raw results and the calculation needed to replay them.

Run `python benchmark/summarize.py` when changing the frozen results or reporting code. If Codex is available, `python benchmark/check_codex.py` checks skill discovery without sending a generation request. [Reproduction guide](docs/reproducing.md)

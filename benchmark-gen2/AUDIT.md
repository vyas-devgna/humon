# Independent audit of Codex's Humon 3.0 (2026-11-28)

Baseline snapshot: `baseline/codex-baseline-2026-11-28.tgz` (read-only), sha256 `ac3bd39dc6b49680887d41bf0163853d85d930ff6698aad43eac162153872d03`. It includes the Codex project (excluding venv, HF cache and local-model binaries), `~/.claude/skills/humon`, `~/.claude/skills/humanizer`, `~/.codex/skills/unaveraged-academic`, `~/.agents/skills/unaveraged-*`, and `~/Downloads/unaveraged-v1.0.0`.

## Verified
- **Detector scores reproduce exactly.** All 162 W-split scores (Desklib, GPT-2 RoBERTa, HC3 RoBERTa) were rescored offline with Codex's pinned checkpoints and `score.py`. The maximum absolute difference was 0.0 (`compare_repro.py`).
- **Frontmatter is valid.** The skill is a single self-contained file with no external dependencies.
- **Codex reported its own limitations honestly.** It did not claim the near-zero objective, and it said the fidelity gate was not passed.

## Defects and unsupported conclusions
1. **No human reference texts.** All 24 benchmark cases are synthetic briefs written by the same investigator. Naturalness could not be compared against human text with the same content. The 14 human controls were unmatched in content, genre and length.
2. **The sample is too small for the claims made.** There were 6 cases per split. The Humon vs raw Desklib difference had a 95% interval of −29.5 to +0.3 pp, which includes zero. Fidelity was 4/6 for both. No improvement over raw output was demonstrated.
3. **The quality rater was not independent.** The W-split quality rater was Codex itself, which also designed the study, saw all variants, and authored the cases.
4. **Two of the three detectors carry no signal.** Both RoBERTa detectors flagged 0/6 raw outputs, so their sub-1% outputs are meaningless. Desklib was the only one that discriminated, and it flagged 3/14 human controls.
5. **The task wording created the detector signal it measured.** Approximate-length targets induce padding (this study: raw Fakespot mean 0.46 → 0.05 when "about N" became "at most N"). Codex's cases did not control for this.
6. **Literature coverage was thin.** The review links 18 unique sources (the requirement was 50+).
7. **Portability was largely untested.** Generators were Claude Haiku/Sonnet plus Qwen3-4B. No GPT or Gemini runs were made, and native Claude invocation was untested.
8. **The README contradicts the install state.** It says the home skill directories were not updated, but `~/.claude/skills/humon/SKILL.md` is byte-identical to the candidate (sha256 `4fb4a7ad…`).
9. **Factorial ablations reversed sign between splits** (interaction −30.9 vs +30.2 pp). Codex correctly declined an additive reading, but the "retained mechanisms" rest on n=3 per cell.
10. **The skill has no anti-padding rule.** It has no instruction against filling a word count, which was the largest single driver of machine-like closers in this study.

## Mechanisms in Humon 3.0 worth keeping
Evidence-to-claim mapping, bidirectional input/output comparison, minimal-intervention revision, section conventions, literal and citation preservation, document-level reconciliation, and the integrity and detector-reporting section. All are retained in Gen II. On the 12-case GPT holdout, Humon 3.0 had no fidelity regression against any arm.

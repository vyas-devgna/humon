# Humon Gen II: results (2026-11-28)

All numbers below were measured in this session. Raw data is in `runs/`; scripts are in this folder.

## Benchmark design (new, not Codex's)
- **Cases:** 16 human-written, CC-BY passages from 2015–2018, all pre-ChatGPT:
  - 6 arXiv abstracts (cs, stat, physics, astro-ph, cond-mat)
  - 6 Europe PMC abstracts (education, public health, ecology, qualitative nursing, sociology, psychology)
  - 4 PMC introductions or discussions of 750–950 words
  - Raw human text stays local (see `cases-manifest.json` for IDs and licences) and is not redistributed.
- **Split:** 4 dev cases (C01, C04, C05, C07) and 12 holdout cases. Same-paper overlap was moved within dev.
- **Fact sheets:** a fact sheet per case (telegraphic notes plus 6–14 atomic checks), extracted by Codex. All source numbers were present except one in C13. Median 5-gram copying from the source was 0.07. One sheet was spot-checked by hand.
- **Task:** draft the section from the notes only, at "about N words (±15%)", where N is the human length.
- **Generators:** GPT-6.1-terra via `codex exec` (medium effort, one batch per arm), and Qwen3-4B-Instruct Q4_K_M locally (greedy, seed 43265, one request per case).
- **Metrics:**
  - Desklib v1.01 and Fakespot RoBERTa (local, pinned)
  - stylometrics
  - a restating-closer index
  - a blinded fidelity grade against the checks (Codex)
  - a blinded human-vs-AI pairwise test (Codex, one session per arm)
  - a blinded per-case ranking of arms (Codex)

## Key findings
1. **Off-the-shelf detectors are invalid on frontier-model academic text.** On the 12 holdout human originals, Desklib had mean 0.44 with 5/12 flagged, and Fakespot had mean 0.25 with 2/12. Every GPT arm scored lower than the human texts (Desklib 0.06–0.28). Over all 16 originals, Desklib flagged 6/16 (37.5% false positives). On Qwen3-4B text, by contrast, both detectors flag almost everything (Fakespot 12/12).
2. **Task wording dominates skill effects.** Changing "about N words" to "at most N words" cut raw-output Fakespot from 0.46 to 0.05 and the closer index from 0.60 to 0.29 (dev, n=4). Padding toward a length target produces summary closers and generic framing. These were the judge's most frequent cues.
3. **No arm passes as human to the pairwise judge.** On the GPT holdout, all six original arms were fooled 0/12. Lite (run separately) was also 0/12. The judge cites idiosyncratic syntax and dense, uneven qualification as the human signal. Near-zero indistinguishability is not reached by any tested prompt.
4. **Fidelity on GPT is at ceiling for every arm** (9–11/12 fully clean). There is no fidelity regression from any skill, including Humon 3.0 and candD. On Qwen3-4B, fidelity collapses for every arm (0–2/12 clean). The 150-word lite prompt was best (91% of checks passed, 1.7 unsupported additions vs 2.2–2.8).
5. **Ranking judge (six arms, GPT holdout)**, mean rank where 1 is most human:
   - Humanizer 2.50, candD 2.58, Humon 3.0 3.67, Unaveraged Academic 3.75, Unaveraged 2.0 4.08, raw 4.42.
   - candD beat Humon 3.0 in 8/12 cases (sign test p=0.39) and raw in 9/12 (p=0.15). Humon 3.0 and Humanizer each beat raw in 9/12 (p=0.15).
   - A re-ranking run moved arms by up to 0.7 rank, and the seven-arm ranking dropped labels. Ranking differences below about 1 rank are within judge noise.
6. **Lite (150 words) vs candD (903 words) on GPT:**
   - Lite had the lowest detector scores of any arm (Desklib 0.06, 0/12 positive; Fakespot 0.09, 1/12) and equal fidelity (10/12) and quality (4.08).
   - It ranked last of seven with the editor judge. Detectors and the expert-style judge disagree, so the detector target alone would select a different prompt than the quality judge.

## Detector means, GPT holdout (n=12 per arm)
| Arm | Skill words | Desklib | Fakespot | Fidelity clean | Quality | Closer index |
|---|---|---|---|---|---|---|
| human originals | – | 0.438 | 0.251 | – | – | 0.41 |
| raw | 0 | 0.254 | 0.202 | 10/12 | 4.08 | 0.52 |
| Unaveraged 2.0 | ~5,500 | 0.283 | 0.156 | 9/12 | 4.00 | 0.45 |
| Unaveraged Academic | 1,603 | 0.237 | 0.106 | 11/12 | 4.08 | 0.44 |
| Humanizer | 5,411 | 0.240 | 0.196 | 10/12 | 4.25 | 0.49 |
| Humon 3.0 (Codex) | 1,215 | 0.282 | 0.125 | 10/12 | 4.08 | 0.51 |
| candD (Gen II) | 903 | 0.173 | 0.129 | 10/12 | 4.17 | 0.48 |
| lite | 150 | 0.061 | 0.087 | 10/12 | 4.08 | 0.40 |

## Ablation path (dev, GPT, n=4; directional only)
- **candA** = Humon core plus density, source-only evaluation, and no scaffolding. Fidelity 4/4 clean vs Humon 3/4 and raw 1/4 (first, leaky judge pass); in the per-arm re-judge, 4/4 vs 3/4 and 3/4.
- **candB** = candA plus a syntactic-texture rule. No measurable change in sentence length (about 20 words in every arm vs 31 human). Retained in short form; its effect is unproven.
- **candC** = candB plus the no-padding and new-final-sentence rules. Under "about N" wording, closer index 0.33 vs Humon 0.43, and Desklib 0.03 vs 0.12. It undershot the requested length (207 vs ~364 words).
- **candD** = candC plus transparent shortfall reporting. Frozen before the holdout (sha256 `077a3ce4…`).

## Decision
candD is the best-supported Gen II candidate. It has:
- 26% fewer instruction words than Humon 3.0
- no fidelity regression
- lower detector means
- a directional ranking gain over Humon 3.0 in one run that reversed in another

It is **not** demonstrated to be meaningfully better than Humon 3.0 at conventional significance. It is published as the 4.0.0 research preview in `humon/SKILL.md`. The 3.0.0 file remains available at tag `v3.0.0-preview.1`.

## Not done / open questions
- The 50-paper literature target was not met. Codex compiled 47 works; 41/47 URLs resolve and the rest are publisher blocks or dead mirrors. No Claude-side full-text verification was done.
- No Claude-model or Gemini generations. The user restricted subagents to Codex; native Claude Code invocation of the skill is untested.
- No human expert raters. All judges are one model family (GPT-6.1-terra), which also generated the main outputs.
- No author-voice transfer test, no revision-mode benchmark, and no non-native-author corpus with verified L1.
- Open question: can any prompt reproduce the "uneven, densely qualified" syntax the judge uses as its human cue, without artificial noise? Instruction alone (candB) did not move sentence length.

# Changelog

## 4.0.0 research preview

- Rewrote the skill around field-appropriate information density, source-only evaluation language, no opening or closing scaffolding, and a no-padding rule that reports a length shortfall instead of filling it. 903 words, down from 1,215.
- Kept the 3.0 mechanisms: evidence mapping, minimal-intervention revision, section conventions, literal and citation preservation, bidirectional input/output checks, and the integrity section.
- Added an independent Gen II benchmark (`benchmark-gen2/`): 16 CC-BY human passages from 2015–2018, fact sheets, seven prompt arms, GPT-6.1 and local Qwen3-4B generators, two pinned local detectors, and blinded fidelity, pairwise and ranking judges.
- Added an audit of the 3.0 evaluation and a 47-work literature table.
- Known limits: all judges are one model family; there are no human raters and no Claude or Gemini generations; the ranking gain over 3.0 is not significant; the detectors score human originals as more AI-like than GPT output.

## 3.0.0 research preview

- Packaged the standalone Humon skill with documentation, an original mascot, and reproducible evaluation artifacts.
- Included section-aware drafting, conservative revision, source alignment, and a final check of factual claims and qualifiers.
- Published the evaluation design within the package, including raw comparisons, ablations, repeat trials, and observed failure cases.
- Verified skill format and local Codex discovery. The primary fidelity gate remains open after two of six held-out passages failed required checks.

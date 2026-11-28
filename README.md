<p align="center">
  <img src="assets/social-preview.png" alt="Humon academic writing skill for Claude Code and Codex, with Quill the proofreader crow" width="880">
</p>

# Humon

**Humon is an academic writing skill for Claude Code and Codex.** It helps draft, revise, and review research papers, theses, and scholarly prose while keeping source claims, citations, numbers, and uncertainty in view.

[Install](#install) · [Try a prompt](#try-it) · [Usage and examples](docs/usage.md) · [Evaluation](docs/evaluation.md) · [Reproduce results](docs/reproducing.md)

> [!NOTE]
> **Research preview (4.0.0).** On a 12-case held-out benchmark built from human-written 2015–2018 passages, Humon 4.0 matched every other arm on fidelity (10/12 fully clean), had lower detector means than Humon 3.0, and ranked above it in 8/12 cases (not statistically significant). No tested prompt made a blinded judge mistake its output for the human original. See [the Gen II results](benchmark-gen2/RESULTS.md). Check generated edits against your sources before using them in a manuscript.

## Install

Clone the repository to get the current `humon/SKILL.md` (4.0.0). The previous 3.0.0 file is at tag [`v3.0.0-preview.1`](https://github.com/vyas-devgna/humon/releases/tag/v3.0.0-preview.1). If Humon is already installed, back up its directory before replacing the file.

```sh
git clone https://github.com/vyas-devgna/humon.git
cd humon
```

| Host | Personal skill file | Invoke |
|---|---|---|
| Claude Code | `~/.claude/skills/humon/SKILL.md` | `/humon` |
| Codex | `~/.agents/skills/humon/SKILL.md` | `$humon` |

**Claude Code**

```sh
mkdir -p ~/.claude/skills/humon
cp -i humon/SKILL.md ~/.claude/skills/humon/SKILL.md
```

**Codex**

```sh
mkdir -p ~/.agents/skills/humon
cp -i humon/SKILL.md ~/.agents/skills/humon/SKILL.md
```

Open a new session if the command does not appear. The skill requires no companion files or runtime packages. The Claude Code instructions follow its documented skill layout. A native invocation in Claude Code remains unverified. [Claude Code skills](https://code.claude.com/docs/en/skills) · [Codex skills](https://developers.openai.com/codex/skills) · [Agent Skills specification](https://agentskills.io/specification)

## Try it

> Revise this results section for an education research journal. Preserve each estimate, denominator, interval, and citation. Keep the exploratory analysis separate. Return the revised text and flag any claim the supplied results do not support.

Supply the passage or research brief, the supporting material, and any journal or course rules. Start with a section you can check line by line. [Usage and examples](docs/usage.md)

## Evaluation and reproducibility

The evaluation includes 227 synthetic generations, 14 documented human controls, and 964 primary measurements from four local detector instruments. On the primary holdout, mean Desklib score moved from 70.73% for raw output to 57.16% for Humon. Other instruments gave mixed results. These values are classifier scores. Authors remain responsible for their claims, citations, and applicable AI-use disclosures. [Evaluation and limits](docs/evaluation.md)

- [Benchmark methods, baseline comparisons, and replay](docs/reproducing.md)
- [28-paper literature review](docs/literature-review.md) and [comparison of writing approaches](docs/comparative-analysis.md)
- [Contributing](CONTRIBUTING.md), [release history](CHANGELOG.md), and [distribution notes](docs/distribution.md)

Quill, the proofreader crow, is the Humon mascot. [Mascot artwork](assets/quill.png)

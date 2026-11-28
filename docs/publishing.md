# Maintainer release guide

**Repository name** `humon`

**Description** Single-file academic writing skill for Claude Code and Codex with source-fidelity checks and reproducible evaluations.

**Topics** `agent-skills`, `academic-writing`, `reproducible-research`, `claude-code`, `codex`

## Prepare a release

1. Choose reuse terms for the original project material and record them in a repository-root `LICENSE` file. Check the scope against the [distribution notes](distribution.md).
2. Keep the runtime skill under `humon/` so the directory name matches the frontmatter. The image for GitHub’s social preview is [assets/social-preview.png](../assets/social-preview.png).
3. Verify discovery with `python benchmark/check_codex.py` if Codex is installed. Build the [frozen tables](reproducing.md#rebuild-the-tables) to check the research records.
4. Use the release title **Humon 3.0.0 research preview**. The [changelog](../CHANGELOG.md) and [evaluation](evaluation.md) describe the scope of the release and its validation limits.

Suggested release copy

> Humon is a single-file academic writing skill for drafting, revising, and reviewing scholarly prose. This research preview adds Quill, a worked editing example, and frozen benchmark data with replay instructions. In the six-case primary holdout, Humon cleared the fidelity gate on four of six cases, and detector results varied by instrument.

[GitHub repository visibility](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility)

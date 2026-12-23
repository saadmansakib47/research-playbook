# Changelog

All notable changes to `research-playbook` will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- Planted-flaw evaluation scenarios under `skills/research-playbook/evals/evals.md` (leakage, unfair baseline/stats/bug rerun, fake citation/anonymity leak).
- Zero-dependency Python scripts and unit tests under `skills/research-playbook/scripts/`: `stats_battery.py`, `citation_check.py`, `anonymity_scan.py`, `json_to_latex.py`, and `test_scripts.py`.
- Reusable Markdown templates under `skills/research-playbook/assets/`: `preregistration.md`, `run-matrix.md`, `claim-evidence-table.md`, `threat-model.md`, `ethics-checklist.md`, and `rebuttal.md`.
- `DRAFT` domain guides (awaiting domain-practitioner review) following the standard 11-section template: `domain-pure-ml.md`, `domain-deep-learning.md`, `domain-genai-agents.md`, `domain-cv.md`, and `domain-embedded.md`.
- Remaining phase guides: `literature.md`, `writing-review.md`, and `submission.md`.
- Priority domain guides following the standard 11-section template: `domain-rl-marl.md`, `domain-vehicular.md`, and `domain-security.md`.
- `skills/research-playbook/references/statistics.md` covering split discipline, statistical unit & hierarchical/stratified bootstrap, power & stopping rules, design/metric-matched tests, Holm–Bonferroni & effect sizes, Clopper–Pearson / distribution checks, baseline tuning parity, run invalidation, diagnostic guardrails, and reporting checklist.
- Repository metadata and contributor files: `LICENSE`, `CHANGELOG.md`, `CONTRIBUTING.md`, `CITATION.cff`, `AGENTS.md`.
- Modular router skill layout under `skills/research-playbook/` with `references/`, `assets/`, `scripts/`, and `evals/`.
- Reference routing table in `skills/research-playbook/SKILL.md`.
- Agent Safety Rules near the top of `SKILL.md`.
- Missing research stages: literature protocol, feasibility & kill criteria, data governance, ethics & safety, threats to validity, citation verification, team & policy rules, artifact readiness, post-submission lifecycle, current-CFP check, and double-blind public-repo policy check.

### Changed
- Moved `SKILL.md` to `skills/research-playbook/SKILL.md`.
- Tightened split discipline (train/dev/final test), statistical unit & hierarchical/stratified bootstrap, paired/metric-matched testing, power-based seed counts & stopping rules, comparable baseline tuning budgets, and invalidation/rerun after bug fixes.

## [0.1.0] - 2026-12-23

### Added
- Initial scaffold of `README.md` and `SKILL.md` covering Phases 1–4.

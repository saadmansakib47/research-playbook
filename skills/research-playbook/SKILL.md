---
name: research-playbook
description: >-
  End-to-end empirical research-to-submission playbook for CS/AI/systems/security
  projects. Guides domain selection, SOTA gap analysis, RQ scoping, pre-flight
  code-vs-claim audits, automated test/eval/stats/interpretation pipelines,
  publication-grade LaTeX drafting, hostile reviewer passes, double-blind
  hygiene, and submission verification. Use when starting a new research project,
  auditing an experiment pipeline, or preparing a conference/journal submission.
---

# Research-to-Submission Playbook

A reusable, battle-tested workflow for taking an empirical CS / AI / systems /
security research project from initial idea to peer-reviewed submission.
Designed to be read directly by humans and followed step-by-step by AI agents.

---

## Agent Safety Rules

- **Never invent results, citations, or runs.** Every number, plot, and reference must trace to an actual artifact or opened source.
- **Never edit raw results.** Keep raw outputs immutable; derive summary tables, plots, and filtered views in new files.
- **Ask before high-impact actions:** long or paid runs, deleting files, publishing, or submitting.
- **Log every deviation** from the pre-registered plan (code changes, dropped configs, added ablations, changed tests or seeds).
- **Separate confirmatory results from exploratory ones.** Label post-hoc findings explicitly as exploratory.

---

## Quick Overview

```text
Phase 1: Discovery & Problem Formulation
   └─> Domain → SOTA & Gaps → RQs → Target Venue → Formalization & Falsification Criteria

Phase 2: Architecture, Pre-Flight Audit & Baselines
   └─> Run Matrix & Test Family → Env & Code → Trivial Heuristics First → Silent-Bug Audit → Auto-Tests

Phase 3: Iterative Experiment Engine
   └─> Queued Runs → Fixed-Seed Eval → Statistical Battery → Diagnostic Interpretation
       → Registry & Modular Log → Stop/Reassess Gate (fix / ablate / accept negative / pivot)

Phase 4: Manuscript, Adversarial Review & Submission
   └─> Official Venue Template → JSON-Generated Tables & Figures → Reviewer #2 Passes
       → Double-Blind & Compliance Sweep → Submit & Record Paper ID
```

---

## Reference Routing

Load only the references relevant to the current project and phase. **A project may load more than one domain file** (e.g., `domain-security.md` + `domain-vehicular.md` for automotive security). References are flat (one level deep) under [`references/`](./references/).

| File | When to Load | Status |
| :--- | :--- | :--- |
| `references/literature.md` | Phase 1 survey, search log, inclusion rules, related-work matrix, pre-submission novelty re-check | Planned |
| `references/statistics.md` | Phase 2 pre-registration/power analysis, Phase 3 statistical battery, bootstrap, corrections, diagnostic flags | Planned (next) |
| `references/writing-review.md` | Phase 4 drafting, tables/figures, claim-evidence trace, threats to validity, Reviewer #2 passes | Planned |
| `references/submission.md` | Phase 4 CFP compliance, citations, anonymity scan, AI disclosure, artifact release, rebuttal, camera-ready | Planned |
| `references/domain-rl-marl.md` | Reinforcement learning / multi-agent RL projects | Planned (priority) |
| `references/domain-vehicular.md` | Vehicular, CAV, V2X, OTA, or automotive-systems projects | Planned (priority) |
| `references/domain-security.md` | Security, adversarial, intrusion-detection, or disclosure projects | Planned (priority) |
| `references/domain-pure-ml.md` | Classical / tabular / pure ML projects | Planned (DRAFT) |
| `references/domain-deep-learning.md` | Deep learning architecture, training, or scaling projects | Planned (DRAFT) |
| `references/domain-genai-agents.md` | LLM, GenAI, RAG, or agentic-system projects | Planned (DRAFT) |
| `references/domain-cv.md` | Computer vision, detection, segmentation, or video projects | Planned (DRAFT) |
| `references/domain-embedded.md` | Embedded, MCU, edge, real-time, or hardware-in-the-loop projects | Planned (DRAFT) |

Companion folders:
- [`assets/`](./assets/) — Reusable templates (preregistration, run matrix, claim-evidence table, threat model, ethics checklist, rebuttal).
- [`scripts/`](./scripts/) — Executable helpers with tests (stats battery, citation check, anonymity scan, JSON-to-LaTeX).
- [`evals/`](./evals/) — Test prompts and expected behaviors (including planted-flaw checks).

---

## Phase 1: Discovery & Problem Formulation

1. **Select domain & sub-area**
   - Prefer domains that compound existing expertise or bridge into high-impact adjacent problems (e.g., *systems/CPS + security*).
   - Survey recent top-venue papers (last 2–4 years) to establish the real SOTA rather than outdated baselines.
   - Maintain a **literature protocol**: search log (queries, databases, dates), inclusion/exclusion rules, and a structured related-work matrix. Schedule a **novelty re-check** right before submission.

2. **Extract research gaps & formulate Research Questions (RQs)**
   - List concrete gaps (missing ablations, unverified assumptions, confounds, scaling limits, security blind spots).
   - Scope RQs aggressively to what your **compute, timeline, and data** can rigorously answer.
   - Run a **feasibility check**: estimate compute, API cost, storage, timeline, and explicit **kill criteria** before investing heavily.

3. **Lock 1–2 candidate venues *early* (primary + backup)**
   - Read the **current Call for Papers (CFP)** each time — do not reuse rules from prior editions.
   - Download the **official LaTeX template** before writing prose.
   - Record:
     - Submission format (1-col vs. 2-col, page limit, short vs. regular track)
     - Abstract word limit and total character limit (if any)
     - Review model (single-blind vs. double-blind)
     - AI-assistance disclosure policy
     - Exact deadline in **both AoE and local timezone**
   - Clarify **team & policy rules** early: authorship roles, supervisor checkpoints, dual-submission restrictions, and preprint/arXiv policy.

4. **Analyze & formalize the problem**
   - Define state/action spaces, threat/fault models, constraints, rewards/objectives, and evaluation metrics.
   - Audit notation against the base paper(s) you extend to avoid acronym or symbol collisions (e.g., reusing an acronym for two different meanings).

5. **Write Hypotheses & Falsification Criteria *before* running experiments**
   - Explicitly state:
     - What evidence **supports** the hypothesis.
     - What evidence **refutes** it.
     - Which primary metric and statistical test family will decide it.

---

## Phase 2: Architecture, Pre-Flight Audit & Baselines

6. **Pre-register the experiment matrix**
   - Plan configurations explicitly: `algorithms × ablations × problem scales × seeds`.
   - Split seeds/data into **train**, **development**, and **final test** sets. Tune and debug on **development only**; open the **final test** only after freezing code. If code changes afterwards, log the change and use **fresh test seeds**.
   - Set seed counts by **pilot variance or power analysis** (**10 seeds** is a starting point, not a universal guarantee). **Fix stopping rules** before adding seeds.
   - Give every compared baseline a **comparable tuning budget**, and record search ranges, trial counts, and the model-selection rule.
   - Lock the **multiple-comparison test family** (e.g., Holm–Bonferroni) *before* inspecting results.

7. **Prepare environment, data, ethics & core implementation**
   - Pin dependencies and record hardware/software versions (Python, PyTorch/CUDA, GPU, OS).
   - Keep configuration centralized and reproducible (fixed seeds, clean CLI flags, deterministic eval mode).
   - **Data governance:** verify leakage checks, dataset licenses, participant consent (if applicable), and document a datasheet or model card.
   - **Ethics & safety:** check IRB / human-subjects requirements, responsible disclosure procedures, and potential misuse / dual-use risks.

8. **Implement trivial heuristic baselines *first***
   - Build simple non-learning baselines (`random`, `greedy`, `sequential`/`rule-based`) and run them **before** launching long training sweeps.
   - Purpose: immediately exposes reward bugs, degenerate optima, constraint leaks, or cases where simple rules outperform learned models.

9. **Pre-flight Code-vs-Claim & Silent-Bug Audit (Mandatory Gate)**
   Before spending serious compute, verify with targeted tests:
   - **Optimizer reachability:** Every trainable module/extractor is actually registered in the optimizer and receives non-zero gradients.
   - **Wrapper & logging order:** Normalization/scaling wraps logging cleanly (e.g., `VecNormalize(VecMonitor(env))`) so logs report true unnormalized metrics.
   - **Flag reachability:** Every CLI/UI ablation flag actually alters the computation as described in the paper (watch out for excluded keys, routing-only tensors, or shadowed configs).
   - **Confound isolation:** Check for bijective identity leakage (e.g., `N_agents == N_types`), mismatched critic/model capacities across baselines, and nondeterministic dict/key ordering.

10. **Build the automated test suite**
    - Unit tests for environment invariants, constraints, metrics, and edge cases.
    - Unit tests for the statistical battery (synthetic inputs with known `p`, `g`, CI, and `χ²`/`JSD` values).
    - Smoke test for the full training → eval → stats pipeline (tiny step count, runs in seconds).
    - Tests for any dashboard or research website (including strict warnings check where applicable).
    - Trigger relevant tests automatically after every code change or batch execution.

---

## Phase 3: Iterative Experiment Engine

Chain the pipeline with **incremental saving** so crashes never discard completed runs:

```text
Train (queued, multi-algo)
  → Fixed-Seed Deterministic Eval (dev for iteration; final test only after code freeze)
  → Automated Statistical Battery
  → Automated Diagnostic Interpretation
  → Update JSON Registry + Human-Readable Run Matrix (.md) + Modular Project Log
```

### Recommended Statistical Battery
- Statistical unit & nesting: Explicitly define the **statistical unit** (usually the independent training run / seed). Use **hierarchical or stratified bootstrap** for episodes or evaluations nested inside seeds so sample size is not inflated.
- Central tendency & spread: `Mean ± SD`, **Interquartile Mean (IQM)** with bootstrap `95% CI` (e.g., 10,000 samples).
- Binary failure/crash rates: exact **Clopper–Pearson `95% CI`**.
- Pairwise tests: Match tests to the experimental design — use **paired** tests where runs are truly paired (e.g., matched seeds/instances) and unpaired otherwise (e.g., Welch's *t*-test), and match the test to the reported metric (**mean vs. IQM**). Apply **Holm–Bonferroni** adjustment across the pre-registered family, plus **Hedges' *g*** effect size.
- Behavioral/distribution checks (when relevant): `χ²`, Jensen–Shannon divergence (**JSD**), or equivalent divergence metrics.
- Generalization & safety checks: out-of-distribution (OOD) / zero-shot transfer and ablation of safety layers (measuring real failure/crash rates).

### Automated Diagnostic Interpretation Guardrails
After each batch, run an interpretation script that summarizes **diagnostic flags** for human review:
- *High variance / bimodal seeds detected* → inspect individual seed trajectories and initialization nondeterminism.
- *Trivial heuristic beats learned models* → investigate reward structure, constraints, or problem difficulty.
- *Large raw effect vanishes after Holm correction* → report honestly as non-significant; consider larger seed count only if justified.
- *Behavioral divergence without performance gain* → document as a specialization vs. efficiency trade-off.
- *OOD anomaly (zero-shot > native training)* → check class-frequency skew or training stability; label untested explanations as hypotheses.

> **Anti-p-hacking rule:** Automated interpretation may *diagnose and suggest hypotheses*, but must **never** silently tune hyperparameters or cherry-pick tests to chase `p < 0.05`.

### Iteration Gate
After each cycle:
1. Read the statistical output and diagnostic flags.
2. Identify whether a **code bug fix**, **new ablation**, **additional scale/seed**, or **clean negative-result acceptance** is warranted.
3. Document diagnosis + fix, commit cleanly, and repeat until the evidence solidly supports or refutes each RQ. After any bug fix, **mark affected runs invalid** and **rerun all compared methods** under the fixed code.
4. Perform a careful **dead-code / legacy-file cleanup pass** before major sweeps (verify nothing active is removed).

---

## Phase 4: Manuscript, Adversarial Review & Submission

11. **Draft directly in the official venue template**
    - Create a dedicated `paper/` directory using the venue's `.sty`/`.cls`/`.bst` from day one.
    - Keep author metadata in a **separate file** (e.g., `Authors.tex`) so switching between double-blind review and camera-ready is a one-line swap.

12. **Single-source-of-truth tables & publication-grade figures**
    - Export tables/LaTeX rows and figures directly from result JSONs — never hand-transcribe numbers.
    - Figure checklist:
      - Readable fonts at final print column width (check PDF at 100% zoom).
      - Legends placed outside data/error bars; no overlapping annotations.
      - Closed-loop diagrams actually show closing feedback arrows.
      - Colorblind-safe palette and high-contrast grayscale legibility.
    - Caption checklist:
      - Concise (1–2 lines), self-contained.
      - Explicitly state bolding rules, error-bar meanings, and any omitted series.

13. **Run 2–3 structured hostile-reviewer ("Reviewer #2") passes *before* deadline day**
    - Trace every claim in the Abstract, Contributions, Results, and Conclusion back to:
      1. Exact table/figure number
      2. Statistical test (including corrected `p`-value)
      3. Actual code behavior
    - Fix one blocker at a time with minimal, surgical edits.
    - Replace overclaiming verbs (`prove`, `decisive`, `purely`) with calibrated empirical language (`show`, `observe`, `under finite budgets`).
    - Disclose limitations and **threats to validity** honestly (internal, external, construct, and statistical — including confounds, non-significance after correction, heuristic performance, and sim-to-real gaps).

14. **Venue compliance & double-blind submission check**
    - **Novelty & citations:** Run a final novelty re-check against newly published work. Open and verify every cited source directly — **never cite from memory**.
    - **Format:** Correct template, page count, abstract word count, total char count, margins, no float-only trailing pages, balanced spacing between stacked floats/captions.
    - **References:** Verify every citation actually supports its claim, check venue/year/volume/pages/DOI, and brace-protect capitalization (`{PPO}`, `{ISO}`, `{CAVs}`, `{UDS}`).
    - **Anonymity (if double-blind):**
      - Search the PDF for author names, emails, affiliations, supervisor names, repo URLs, and website URLs (`0` matches).
      - Clear PDF `Author` metadata (`\hypersetup{pdfauthor={}}`).
      - Use an anonymous filename (e.g., `Venue_2027_Anonymous.pdf`).
    - **AI disclosure:** Include any required AI-assistance declaration under the venue's specified heading and obtain co-author sign-off.
    - **Artifact readiness:** Test clean-machine reproduction and prepare an archived release with a DOI (when permitted by the venue).
    - **Submission:** Upload → preview inside the submission portal → verify confirmation email & **record the Paper ID** → save an exact copy of the submitted PDF.

15. **Post-submission lifecycle**
    - **Rebuttal / author response:** Answer reviewer questions directly using verified runs, tables, and statistics — never fabricate new numbers under time pressure.
    - **Revision after rejection:** Triage reviewer feedback, separate valid methodological gaps from venue mismatch, fix root issues, and update the pre-submission checklist before resubmitting.
    - **Camera-ready:** Restore author metadata, un-anonymize approved repo/artifact links, verify copyright/licensing forms, and archive the final PDF and DOI-backed artifact.

---

## Core Best Practices

- **`.agentignore`:** Exclude checkpoints, huge logs, raw data dumps, virtualenvs, and compiled artifacts to keep AI context clean and token-efficient.
- **Modular project log:** Split logs by phase (`docs/project_logs/phase_01.md`, `phase_02.md`, ...) instead of one bloated file, linked from a concise index.
- **Dual run registry:** Maintain both a machine-readable `training_registry.json` and a human-readable batch matrix `.md` mapping run IDs → configs → hardware → results.
- **Up-to-date `README.md`:** Exact copy-paste commands for setup, training, evaluation, dashboard, statistical battery, figure generation, tests, and website.
- **Dedicated local dashboard (Web UI):** Build a minimal local web dashboard with presets, paper defaults, and a sequential multi-algorithm queue — and smoke-test the queue end-to-end before launching long runs.
- **Public research website (GitHub Pages):** Build early, sync metrics automatically from exported `summary.json`, cover it with automated tests (`python -W error`), and **keep links out of double-blind review PDFs** until camera-ready.
- **Protect starred GitHub repos during double-blind review:** First check whether keeping a public repo violates the venue's anonymity policy. Never switch a starred public repo to private (GitHub permanently deletes stars). Where allowed, keep the code repo public without adding the new paper title/PDF, and push the manuscript to a **separate private repo** until acceptance/camera-ready.
- **Commit hygiene:** Commit after every verified milestone (bug fix, test pass, experiment batch, review pass) so everything stays revertible and auditable.

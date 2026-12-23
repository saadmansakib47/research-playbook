# Pre-Registration & Experiment Plan

> Copy this file into your project (`docs/preregistration.md`) **before** running final experiments. Freeze it with a git commit hash. Log any later change under **Deviations** — never overwrite the original plan silently.

- **Project / Paper Working Title:** `<title>`
- **Primary Venue (backup):** `<venue & current CFP year>` (`<backup>`)
- **Freeze Date & Commit Hash:** `<YYYY-MM-DD>` / `<git-sha>`
- **Author(s):** `<names or anonymized ID>`

## 1. Research Questions, Hypotheses & Falsification Criteria

| ID | Research Question | Hypothesis | Primary Metric | Evidence Supporting | Evidence Refuting |
| :--- | :--- | :--- | :--- | :--- | :--- |
| RQ1 | `<question>` | `<hypothesis>` | `<metric>` | `<criterion>` | `<criterion>` |
| RQ2 | `<question>` | `<hypothesis>` | `<metric>` | `<criterion>` | `<criterion>` |

## 2. Data / Scenario Splits

| Split | Purpose | Exact Seeds / IDs / Time Window | Count |
| :--- | :--- | :--- | :--- |
| Train | Training / fitting | `<list or file path>` | `<n>` |
| Development (dev) | Debugging, architecture, HP tuning | `<list or file path>` | `<n>` |
| Final Test (locked) | Opened **once** after code freeze | `<list or file path>` | `<n>` |

- **Leakage checks planned:** `<describe duplicate, temporal, subject/scene, or ID checks>`

## 3. Experiment Matrix & Baseline Fairness

- **Algorithms / methods compared:** `<proposed, trivial heuristics, canonical baselines, ablations>`
- **Statistical unit:** `<e.g., independent training run (seed)>`
- **Seed count rationale (pilot variance / power analysis):** `<justification; 10 is a starting point, not a guarantee>`
- **Stopping rule (fixed before running):** `<exact rule — no optional stopping>`
- **Tuning parity:**

| Method | Search Ranges | Trial Budget | Selection Rule (dev only) | Model Capacity / Params |
| :--- | :--- | :--- | :--- | :--- |
| Proposed | `<ranges>` | `<n>` | `<metric on dev>` | `<params>` |
| Baseline 1 | `<ranges>` | `<n>` | `<metric on dev>` | `<params>` |

## 4. Statistical Analysis Plan (Locked)

- **Point estimate & uncertainty:** `<e.g., Mean ± SD, IQM [95% hierarchical bootstrap CI, B=10,000], k/n [Clopper–Pearson 95% CI]>`
- **Pairwise test(s) (matched to design & metric):** `<paired/unpaired + exact test>`
- **Multiple-comparison family & adjustment:** `<family list>` / `Holm–Bonferroni (alpha = 0.05)`
- **Effect size metric:** `<e.g., Hedges' g, IQM difference, rate difference>`
- **Confirmatory vs. exploratory boundary:** `<list confirmatory analyses; everything else is exploratory>`

## 5. Feasibility & Kill Criteria

- **Compute / API budget / storage cap:** `<limits>`
- **Timeline checkpoints:** `<milestones>`
- **Kill / pivot criteria:** `<conditions under which the project stops or pivots>`

## 6. Deviation Log

| Date | Commit | What Changed | Reason | Impact on Confirmatory / Test Seeds |
| :--- | :--- | :--- | :--- | :--- |
| `<YYYY-MM-DD>` | `<sha>` | `<change>` | `<reason>` | `<e.g., fresh test seeds required>` |

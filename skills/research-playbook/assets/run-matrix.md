# Experiment Run Matrix

> Human-readable companion to your immutable `training_registry.json`. Never delete or overwrite rows for buggy/invalid runs — mark them `INVALID` with a reason and commit hash, then rerun **all** compared methods under the fixed code.

- **Project:** `<title>`
- **Current Frozen Commit:** `<git-sha>`
- **Last Updated:** `<YYYY-MM-DD>`

## Batch Summary

| Run ID | Method / Ablation | Scale / Scenario | Split (`train`/`dev`/`test`) | Seeds (`n`) | Tuning Config / Budget | Hardware & Env | Raw Output Path | Status (`VALID` / `INVALID` / `RUNNING`) | Notes / Bug Ref |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `B001` | `heuristic-random` | `<env/data>` | `dev` | `0..9` (`10`) | `none` | `<GPU/CPU, OS>` | `results/B001/` | `VALID` | Sanity check |
| `B002` | `proposed` | `<env/data>` | `dev` | `0..9` (`10`) | `<ref>` | `<GPU/CPU, OS>` | `results/B002/` | `INVALID` | Wrapper bug fixed in `<sha>`; rerun all |

## Key Rules

- Raw result files inside `results/<Run ID>/` are **immutable**.
- Derive summary tables, CIs, and plots into a separate folder (e.g., `derived/` or `paper/generated/`).
- Separate **confirmatory** (`final test`) batches from **exploratory** or `dev` batches explicitly.

# Statistics & Experimental Rigor Guide

Detailed guidance for statistical design, analysis, and reporting in empirical CS / AI / systems / security research. Load this reference alongside [`../SKILL.md`](../SKILL.md) during **Phase 2** (pre-registration, power analysis, splits) and **Phase 3** (statistical battery, diagnostic interpretation, iteration gate).

---

## 1. Pre-Registration & Split Discipline

Before inspecting test performance:

1. **Split into three strictly disjoint sets:**
   - **Train:** used for optimization / fitting.
   - **Development (dev):** used for debugging, architecture choices, and hyperparameter tuning.
   - **Final test:** locked until code, hyperparameters, and baselines are frozen.
2. **Post-freeze rule:** If code or configs change after opening the final test set, **log the deviation**, mark the earlier test numbers as invalidated/exploratory, and evaluate on **fresh test seeds** (or a fresh held-out split).
3. **Lock the analysis plan:** Record the primary metric, secondary metrics, comparison pairs, test family, alpha level (typically `0.05`), and stopping rule *before* launching the final sweep.
4. **Separate confirmatory vs. exploratory:** Any test, subgroup, or metric added after seeing results must be labeled **exploratory** — never mixed silently into the confirmatory claims.

---

## 2. Statistical Unit & Nesting

- **Define the statistical unit explicitly.** In stochastic training (ML, DL, RL, MARL), the independent unit is almost always the **training run (seed)** — *not* individual evaluation episodes, timesteps, or tokens.
- **Avoid pseudoreplication:** Treating `10 seeds × 100 episodes = 1,000` independent samples drastically underestimates variance and inflates false positives.
- **Handling nested evaluations (episodes/tasks inside seeds):**
  - First aggregate per seed (e.g., mean or median episode metric per seed) when running seed-level tests.
  - Use **hierarchical (cluster) bootstrap** when computing population CIs across seeds and episodes: resample **seeds with replacement** at the outer level, then resample **episodes/tasks within each sampled seed** at the inner level (e.g., `B = 10,000` resamples).
  - Use **stratified bootstrap** when evaluation spans distinct task classes, maps, or fault scenarios so every stratum keeps its intended weight.

---

## 3. Sample Size, Power & Stopping Rules

- **10 seeds is a starting point, not a universal guarantee.** Small effect sizes or bimodal training curves often need more runs; very tight deterministic simulations may need fewer.
- **Estimate seed count before the main sweep:**
  - Run a small **pilot** on the **development** set to measure between-seed variance.
  - Use that variance and the **minimum practically meaningful effect size** (not just "any non-zero difference") to estimate required runs via power analysis or desired CI half-width.
- **Fix stopping rules in advance:** Never run "a few more seeds until `p < 0.05`." Optional stopping inflates false-positive rates. If you must extend sample size (e.g., to narrow a wide CI), decide and log the new target count before running the extra seeds, and prefer sequential/anytime-valid reporting if stopping is data-dependent.

---

## 4. Matching Tests to the Experimental Design & Metric

Choose the test *because* it matches both the pairing structure and the reported summary statistic:

| Design / Structure | Reported Metric | Recommended Comparison |
| :--- | :--- | :--- |
| **Unpaired** independent runs (different random seeds, no shared test draw) | **Mean** | Welch's *t*-test (does not assume equal variances) |
| **Paired** runs (matched task instances, paired initializations, or paired eval seeds sharing the same random draw per unit) | **Mean difference** | Paired *t*-test on per-unit differences (or paired permutation test) |
| Skewed / heavy-tailed / outlier-prone scores | **IQM** (25% trimmed mean) | Stratified/hierarchical bootstrap CI for the **difference in IQM** (or paired bootstrap on differences when paired) |
| Skewed / ordinal / rank-based comparison | **Median** | Paired: Wilcoxon signed-rank test; Unpaired: Mann–Whitney *U* (note: tests stochastic dominance / shift, not mean) |
| Binary outcome (success / crash / detection / violation) | **Rate / Proportion** | Exact **Clopper–Pearson 95% CI** per method; paired: McNemar's test; unpaired: Fisher's exact test or Newcombe CI for rate difference |

> **Consistency check:** Never run a mean-based test (e.g., Welch's *t*-test) and use its `p`-value to claim significance for an **IQM** or **median** difference. Match the test statistic directly to the metric you claim.

---

## 5. Multiple-Comparison Control & Effect Sizes

- **Lock the comparison family *before* viewing results.** Define exactly which pairwise comparisons belong to the primary family (e.g., proposed method vs. each baseline on the primary metric).
- **Adjust `p`-values across the family:** Use **Holm–Bonferroni** (uniformly more powerful than plain Bonferroni while controlling family-wise error rate under arbitrary dependence). For large exploratory sweeps, Benjamini–Hochberg (FDR) may be reported *separately* as exploratory.
- **Always report effect sizes alongside `p`-values:**
  - Continuous mean comparisons: **Hedges' *g*** (small-sample bias-corrected Cohen's *d*) with 95% CI.
  - IQM/median comparisons: absolute and relative **difference in IQM/median** with bootstrap 95% CI.
  - Binary rates: **absolute rate difference** (percentage points) and Clopper–Pearson / difference CI.
- Statistical significance without practical magnitude is weak evidence; report both.

---

## 6. Binary Safety, Failure & Distribution Checks

- **Failure / crash / violation rates:** Report `k / n` counts explicitly alongside percentages and exact **Clopper–Pearson 95% CI** (important when `k = 0` or `n` is small — never report `0% ± 0%`).
- **Behavioral / policy / action distributions** (when relevant): Use **Jensen–Shannon divergence (JSD)**, total variation distance, or `χ²` tests on contingency tables to quantify whether behaviors genuinely differ across conditions. Pair divergence checks with performance metrics so behavioral shifts are not mistaken for improvements.
- **OOD / zero-shot & safety-layer ablations:** Report failure rates both *with* and *without* safety guards, using the exact same evaluation splits and Clopper–Pearson intervals.

---

## 7. Baseline Fairness & Tuning Parity

- Give every compared baseline a **comparable tuning budget** (wall-clock, compute, or number of trials).
- Record and report:
  - **Search ranges** for tuned hyperparameters.
  - **Number of trials** per method.
  - **Selection rule** (always on the **development** set, never final test).
- If a baseline uses published defaults because re-tuning is infeasible, state that explicitly as a limitation / threat to validity.

---

## 8. Bug Fixes & Run Invalidation

When a bug affecting training, evaluation, logging, or metrics is found:

1. **Do not edit or overwrite raw results.** Keep them untouched for auditability.
2. **Mark affected runs invalid** in the run registry (`training_registry.json`) and run matrix (`.md`) with a pointer to the bug and commit hash.
3. **Rerun *all* compared methods** under the fixed code — never compare a newly fixed method against old runs from the buggy version.

---

## 9. Automated Diagnostic Flags & Anti-p-Hacking Rules

After each batch, inspect automated diagnostic flags before drawing conclusions:

- **High variance / bimodal seeds:** Inspect per-seed learning curves, initialization nondeterminism, and failed seeds. Do *not* silently drop "bad" seeds.
- **Trivial heuristic beats learned models:** Audit reward/loss design, constraints, leakage, or problem difficulty before tuning larger networks.
- **Large raw effect vanishes after Holm–Bonferroni:** Report honestly as **non-significant** under the pre-registered family.
- **Behavioral divergence without performance gain:** Document as a trade-off or specialization rather than an improvement.
- **OOD anomaly (zero-shot > in-distribution):** Check class-frequency skew, distribution shift, or training instability; label untested explanations explicitly as *hypotheses*.

> **Anti-p-hacking rule:** Automated diagnostics may *flag issues and suggest hypotheses*, but must **never** silently tune hyperparameters, drop outlier seeds, swap test families, or cherry-pick metrics to chase `p < 0.05`.

---

## 10. Minimum Reporting Checklist

Before finalizing any table, figure, or claim:

- [ ] Statistical unit clearly stated (e.g., `n = 10 independent training runs`).
- [ ] Train / dev / final test separation documented; any post-freeze changes logged.
- [ ] Both point estimate and uncertainty interval reported (`Mean ± SD`, `IQM [95% CI]`, or `k/n [Clopper–Pearson 95% CI]`).
- [ ] Exact bootstrap method stated (hierarchical/stratified, number of resamples `B`, random seed).
- [ ] Exact test named, pairing status stated, and **matched to the reported metric**.
- [ ] Multiple-comparison adjustment applied (e.g., Holm–Bonferroni) and **family size** stated.
- [ ] Effect size reported alongside adjusted `p`-value.
- [ ] Confirmatory vs. exploratory analyses clearly separated.
- [ ] Baseline tuning budget, search ranges, trials, and selection rule reported.
- [ ] Raw result files immutable; summary tables/plots generated by script.

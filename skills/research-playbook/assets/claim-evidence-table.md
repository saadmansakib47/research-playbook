# Claim-Evidence Traceability Table

> Complete this during **Phase 4** before submission (and during Reviewer #2 passes). Every major claim in the Abstract, Contributions, Results, and Conclusion must map to an exact artifact, statistical backing, and verified code behavior.

| ID | Section & Exact Claim (calibrated wording) | Confirmatory / Exploratory | Artifact (Table / Fig) | Metric & Uncertainty (`n = ...`) | Statistical Test, Adj. `p`, Effect Size | Code / Config Verified? | Notes / Caveats |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| C1 | Abstract: `<claim>` | Confirmatory | Table 1 | `<IQM [95% CI]>` | `<test, p_holm, g>` | `[ ]` (`file:line`) | `<limits>` |
| C2 | Results: `<claim>` | Confirmatory | Fig. 2 | `<k/n [CP 95% CI]>` | `<test, p_holm, diff>` | `[ ]` (`file:line`) | `<limits>` |
| C3 | Discussion: `<observation>` | Exploratory | Table 3 | `<metric>` | `Not in primary family` | `[ ]` (`file:line`) | Label exploratory |

## Overclaim Audit

- [ ] No unsupported `prove`, `decisive`, `purely`, `always`, or `guarantees`.
- [ ] Non-significant effects after Holm–Bonferroni are reported honestly as non-significant.
- [ ] Untested causal explanations are explicitly labeled as *hypotheses*.

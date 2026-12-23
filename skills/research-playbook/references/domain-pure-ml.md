# Domain Guide: Classical / Pure Machine Learning (`DRAFT`)

> **Status: `DRAFT`** — Starter checklist awaiting review by a domain practitioner. Verify venue rules, baselines, and citations directly before use.

Load alongside [`../SKILL.md`](../SKILL.md) and [`./statistics.md`](./statistics.md) for classical, tabular, statistical, or general supervised/unsupervised ML projects.

---

## 1. Scope

Empirical research on tabular, structured, time-series, or classical ML algorithms (e.g., linear/kernel models, tree ensembles, clustering, dimensionality reduction, Bayesian/probabilistic methods, feature engineering).

## 2. Venues

Examples to consider (always read the **current CFP** before targeting — do not reuse rules from prior editions):
- NeurIPS, ICML, ICLR, AISTATS, UAI, KDD, ECML-PKDD, AAAI, JMLR, TMLR, Machine Learning.

## 3. Standard Datasets / Simulators

- Multiple diverse benchmark datasets (avoid conclusions from a single small dataset).
- Common benchmark suites (e.g., OpenML, UCI, domain-specific tabular/time-series repositories).
- Pin exact dataset versions, download dates, preprocessing steps, licenses, and fixed split indices.

## 4. Required Baselines

- **Trivial baselines first:** majority class / mean predictor, simple linear/logistic regression, shallow decision tree.
- **Strong tabular/classical baselines:** tuned gradient-boosted trees (e.g., XGBoost/LightGBM/CatBoost), random forests, SVMs, regularized linear models, plus relevant neural baselines when claimed.
- **Comparable tuning budget:** identical search strategy, trial budget, wall-clock limit, and **dev-only** model selection rule for every compared method.

## 5. Metrics

- Match metrics to task & imbalance: AUROC, PR-AUC, log-loss / Brier score (calibration), F1/MCC, RMSE/MAE/R² (regression).
- Uncertainty across **multiple independent splits / seeds** (and across multiple datasets): `Mean ± SD`, IQM + bootstrap `95% CI`, and statistical tests matched to paired/unpaired design.
- Runtime, memory footprint, and hyperparameter sensitivity.

## 6. Common Pitfalls

- **Data leakage:** fitting scalers, encoders, imputers, PCA, or feature selection on the combined train+test set; leaking future timestamps in time-series splits; duplicate rows across splits.
- **Unfair baseline tuning:** tuning the proposed model extensively while evaluating baselines with default hyperparameters.
- **Single-dataset overfitting:** claiming generality from one or two narrow datasets instead of diverse, multi-dataset evaluations.
- **Ignoring class imbalance or calibration:** reporting bare accuracy on skewed data or probability-dependent decisions without calibration checks.
- **Unreported preprocessing differences:** changing missing-value handling or outlier filtering between methods.

## 7. Ethics

- Document dataset provenance, licenses, consent, and potential demographic/proxy biases (especially in healthcare, finance, hiring, or criminal-justice settings).
- Perform subgroup error analysis when predictions affect people.
- Include a datasheet or model card for newly released datasets/models.

## 8. Artifact Expectations

- Exact preprocessing pipeline inside cross-validation / train-only fit blocks (e.g., scikit-learn `Pipeline`).
- Fixed train/dev/final-test split indices, hyperparameter search spaces, trial counts, and random seeds.
- Scripts that regenerate every table, plot, and statistical test from immutable raw outputs.

## 9. Pre-Submission Checklist

- [ ] **Leakage audit passed** (all transforms fit strictly inside train/dev; no duplicate rows or future leakage).
- [ ] **Multiple diverse datasets** evaluated with fixed train/dev/final-test splits.
- [ ] **Tuning fairness verified** (comparable budgets, search ranges, trial counts, and dev-only selection reported).
- [ ] Trivial and strong classical baselines included (especially tuned GBDTs for tabular tasks).
- [ ] Task-appropriate metrics (including imbalance & calibration checks) reported with uncertainty intervals.
- [ ] Dataset licenses, biases, and subgroup limits documented where applicable.

## 10. Sources

- *Pending practitioner review — add and verify primary references directly before promoting from `DRAFT`.*

## 11. Last-Verified Date

`DRAFT — unverified (drafted 2026-12-23)`

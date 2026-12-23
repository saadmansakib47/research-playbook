# Domain Guide: Security & Adversarial ML

Load alongside [`../SKILL.md`](../SKILL.md) and [`./statistics.md`](./statistics.md) for computer security, network/system security, intrusion detection, malware analysis, OTA/firmware security, and adversarial ML projects. Combine with other domain guides when applicable (e.g., `domain-vehicular.md` for automotive security).

---

## 1. Scope

Empirical security research evaluating attacks, defenses, detection systems, anomaly detectors, robustness mechanisms, or security protocols across networks, endpoints, software, cyber-physical systems (CPS), or ML models themselves.

## 2. Venues

Examples to consider (always read the **current CFP** before targeting — do not reuse rules from prior editions):
- Flagship security: IEEE S&P, USENIX Security, ACM CCS, NDSS
- Applied / specialized security: ACSAC, RAID, EuroS&P, ESORICS, WiSec, AsiaCCS, DIMVA
- Journals: IEEE T-DSC, IEEE T-IFS, ACM TOPS, Computers & Security

## 3. Standard Datasets / Simulators

- Domain-dependent (e.g., malware, NIDS, host logs, binary analysis, vehicle CAN/V2X, or synthetic testbeds).
- **Mandatory dataset audit before use:** verify provenance, labeling methodology (e.g., AV-engine label noise), timestamp availability for temporal splits, collection artifacts, and licensing.
- Prefer live testbeds, realistic replays, or carefully justified emulators alongside static datasets to avoid lab-only blind spots.

## 4. Required Baselines

- **Simple / classical security baselines:** signature/rule-based detectors, threshold heuristics, or lightweight statistical baselines (run *first*).
- **Current domain SOTA baselines:** comparable ML/non-ML defenses tuned on the same **dev** split with comparable budgets and operational constraints.
- **No-defense / no-mitigation baseline** and (where applicable) **adaptive attacker** baseline targeting the proposed defense directly.

## 5. Metrics

- **Never rely on accuracy alone** on imbalanced security data.
- **Base-rate-aware metrics:** explicitly report **False Positive Rate (FPR)**, **True Positive Rate (TPR) / Recall**, **Precision**, **False Discovery Rate (FDR)**, and operational alert volume at realistic deployment base rates.
- **Imbalanced curves:** PR-AUC, ROC-AUC (especially low-FPR region such as TPR@FPR = 10⁻³ or 10⁻⁴), and exact counts (`TP / FP / TN / FN`).
- **Uncertainty:** Exact **Clopper–Pearson `95% CI`** for rare-event detection/evasion/failure rates.
- **Operational cost:** inference latency, memory/bandwidth overhead, update cost, and analyst triage burden.
- **Temporal stability:** performance degradation across future time windows (concept drift).

## 6. Common Pitfalls

Based on empirical audits of security ML papers (see Sources):
- **Explicit threat model missing:** failing to define attacker goals, knowledge (white/gray/black-box), capabilities, constraints, and trust boundaries.
- **Data snooping / leakage:** fitting scalers, feature selectors, or vocabularies on test/future data, or leaking label-correlated artifacts.
- **Sampling bias & spurious correlations:** learning collection artifacts (timestamps, IP ranges, headers, compiler quirks) rather than threat semantics.
- **Label inaccuracy:** treating noisy heuristics or conflicting third-party AV labels as exact ground truth.
- **Temporal violation (missing temporal splits):** random k-fold splitting across time lets future malware/attacks train detectors for past ones; **train on the past, test on the future**.
- **Base rate fallacy:** reporting "99% accuracy" or "1% FPR" without calculating the resulting flood of false positives when real attacks are rare.
- **Unrealistic / non-adaptive adversary:** evaluating only against oblivious or functionality-breaking attacks instead of realistic, **adaptive attackers** who know the defense.
- **Lab-only evaluation & ignoring concept drift:** assuming stationary distributions without evaluating deployment friction or drift over time.

## 7. Ethics

- **Responsible disclosure:** follow coordinated vulnerability disclosure (CVD) timelines with affected vendors/maintainers before publishing real-world exploits or zero-days.
- **Dual-use & misuse risk:** assess whether releasing exploit code, weaponized payloads, or attack datasets could cause real harm; consider gated access or defensive-only artifacts where warranted.
- **Human subjects / traffic / privacy:** obtain IRB approval and legal authorization before scanning external networks, collecting live traffic, or testing on third-party infrastructure.
- Document ethics considerations clearly (many security venues require an explicit Ethics Considerations section).

## 8. Artifact Expectations

- Explicit threat model document (e.g., `assets/threat-model.md`).
- Reproducible evaluation harness with exact **temporal** and entity-disjoint split definitions, feature-extraction scripts, and pinned versions.
- Safe-to-release code/data (sanitized logs, no live malware without controlled distribution, no unpatched weaponized exploits).
- Clear documentation of operational assumptions, hardware/network setup, and limitations.

## 9. Pre-Submission Checklist

- [ ] Threat model explicitly states attacker goals, knowledge, capabilities, constraints, and trust boundaries.
- [ ] **Temporal splits** enforced (train on past, validate on dev window, test on strictly future window).
- [ ] **Base rate** explicitly stated; FPR, TPR, Precision/FDR, and alert-volume implications reported (not bare accuracy).
- [ ] Evaluation includes a realistic, functionality-preserving **adaptive attacker** where applicable.
- [ ] Data-snooping, label-noise, and spurious-correlation audits completed and documented.
- [ ] Responsible disclosure, dual-use risk, and legal/IRB authorization verified and written up.
- [ ] Baselines include simple rule/heuristic checks plus fairly tuned SOTA under matched constraints.
- [ ] Concept drift / temporal decay and operational overhead measured and discussed.

## 10. Sources

- Arp, D., Quiring, E., Pendlebury, F., Warnecke, A., Pierazzi, F., Wressnegger, C., Cavallaro, L., & Rieck, K. (2022). *Dos and Don'ts of Machine Learning in Computer Security*. 31st USENIX Security Symposium (Distinguished Paper Award). [USENIX Security '22](https://www.usenix.org/conference/usenixsecurity22/presentation/arp)

## 11. Last-Verified Date

`2026-12-23`

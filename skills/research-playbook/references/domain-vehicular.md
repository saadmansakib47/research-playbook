# Domain Guide: Vehicular, CAV, V2X & Automotive Systems

Load alongside [`../SKILL.md`](../SKILL.md) and [`./statistics.md`](./statistics.md) for connected and autonomous vehicles (CAVs), V2X communications, vehicular networks, traffic control, and automotive software/OTA research. Combine with `domain-rl-marl.md` and/or `domain-security.md` when applicable.

---

## 1. Scope

Empirical research on road-vehicle systems: V2X/VANET communications, cooperative driving/platooning, traffic/intersection optimization, automotive E/E architectures, in-vehicle networks (CAN/Ethernet/UDS), over-the-air (OTA) software updates, and automotive cybersecurity/safety.

## 2. Venues

Examples to consider (always read the **current CFP** before targeting — do not reuse rules from prior editions):
- Intelligent transportation & vehicular: IEEE IV, IEEE ITSC, IEEE VTC, IEEE VNC, VEHITS, IEEE T-ITS, IEEE T-VT, IEEE T-IV, Transportation Research Part C
- Automotive security & safety: AutoSec, escar, ACM CCS / NDSS / USENIX Security (when core security contribution is broad)
- CPS / IoT / Embedded crossover: ICCPS, RTSS, IEEE IoT-J

## 3. Standard Datasets / Simulators

- **Traffic & mobility:** SUMO (Eclipse), Vissim, MATSim — always pin exact **simulator version** and config files.
- **Autonomous driving / sensor sim:** CARLA, LGSVL/AWSIM, Highway-Env.
- **Network / V2X simulation:** OMNeT++ with Veins / INET / Simu5G, ns-3 (with VANET/NR-V2X modules).
- **Coupled / domain-specific:** custom E/E, CAN/UDS, or OTA update simulators — explicitly document fidelity boundaries and assumptions.
- Record **mobility** assumptions (map/topology, vehicle density, driver/car-following model, lane changes) and **network** assumptions (PHY/MAC protocol, DSRC vs. C-V2X/NR-V2X, channel/fading model, packet loss, latency, bandwidth, penetration rate).

## 4. Required Baselines

- **Trivial / classical baselines:** fixed-time or rule-based controllers, sequential/FIFO schedules, greedy heuristics, or static safety checks (run *first*).
- **Standard domain protocols / policies:** widely used non-learning or conventional scheduling/routing/control schemes under identical mobility and network parameters.
- **Learning baselines** (if using ML/RL/MARL): tuned fairly on the **dev** split with matched compute/capacity/observation assumptions.
- **Ablations:** isolate safety guards, communication/V2X channels, fallback mechanisms, and security checks.

## 5. Metrics

- **Safety & reliability:** collision rate, near-miss / TTC (time-to-collision), safety-constraint or invariant violation rate, rollback/recovery rate, with exact **Clopper–Pearson `95% CI`** (`k / n`).
- **Mobility / efficiency:** travel time, delay, throughput, queue length, energy/fuel consumption.
- **Communication / OTA:** packet delivery ratio (PDR), end-to-end latency (mean + tail percentiles p95/p99), bandwidth overhead, update completion time, downtime.
- **Cybersecurity (when relevant):** detection TPR/FPR at realistic base rates, attack-impact mitigation, TARA risk mapping.
- **Statistical reporting:** aggregate by independent **simulation seed / run** (not individual vehicles or timesteps inside one run).

## 6. Common Pitfalls

- **Missing simulator versions & configs:** failing to pin SUMO/CARLA/OMNeT++/ns-3 versions, road networks, and random seeds prevents reproduction.
- **Unstated mobility/network assumptions:** assuming ideal zero-loss, zero-latency, 100% V2X penetration, or uniform traffic without testing degraded/mixed-traffic regimes.
- **Ignoring regulatory/standards context (where relevant):** omitting alignment with **ISO/SAE 21434:2021** (automotive cybersecurity engineering & TARA), **UN R155** (CSMS), or **UN R156** (SUMS / software updates) when claiming practical automotive/OTA readiness.
- **Sim-to-real gap understated:** treating pure simulation outcomes as deployment-ready without quantifying unmodeled physics, hardware/ECU timing, sensor noise, channel fading, or human-driver behavior.
- **Pseudoreplication across vehicles:** treating `50 vehicles × 10 runs` as `500` independent runs instead of `10` coupled simulation runs.
- **Security/safety conflation:** improving average throughput while quietly increasing tail collision, bricking, or update-failure risk.

## 7. Ethics

- **Safety-first claims:** never claim road-safety readiness or compliance certification from simulation studies alone.
- **Responsible disclosure:** follow coordinated disclosure for real ECU, telematics, CAN/UDS, or V2X vulnerabilities.
- **Privacy & location data:** anonymize and obtain consent/ethics approval for naturalistic driving, GPS trajectory, or fleet-telemetry datasets.

## 8. Artifact Expectations

- Exact simulator versions, container/environment files, map/route/scenario files, network `.ini`/`.xml` configs, and random seeds.
- Clear distinction between **simulated**, **hardware-in-the-loop (HIL)**, and **real-vehicle** experiments.
- Documented standards mapping (e.g., which ISO/SAE 21434 work products, UN R155/R156 requirements, or assumptions are addressed vs. out of scope).
- Immutable raw simulation logs and scripts generating all tables, CIs, and plots.

## 9. Pre-Submission Checklist

- [ ] Exact simulator, framework, and physics/network module versions pinned and reported.
- [ ] Mobility assumptions (map, density, driver model, penetration rate) and network assumptions (channel, loss, latency, bandwidth) explicitly documented.
- [ ] Degraded/stressed scenarios (packet loss, congestion, fault injection, OOD maps/traffic) evaluated alongside nominal runs.
- [ ] **ISO/SAE 21434**, **UN R155** (CSMS), and **UN R156** (SUMS) referenced accurately where relevant — without overclaiming formal certification.
- [ ] Sim-to-real limitations and threats to validity stated clearly.
- [ ] Tail/safety metrics reported with exact counts and Clopper–Pearson `95% CI` (not just averages).
- [ ] Statistical unit is the independent simulation run/seed (not individual vehicles/packets inside a coupled run).
- [ ] If combined with ML/RL or security, corresponding checklists in `domain-rl-marl.md` and/or `domain-security.md` are also satisfied.

## 10. Sources

- ISO/SAE 21434:2021 — *Road vehicles — Cybersecurity engineering* (joint ISO & SAE International standard, published August 2021). See [UNECE overview & relationship with WP.29](https://unece.org/transport/vehicle-regulations/wp29-world-forum-harmonization-vehicle-regulations-0) (check ISO/UNECE official pages for latest amendments).
- UN Regulation No. 155 (UN R155) — *Cyber Security and Cyber Security Management System (CSMS)*, UNECE WP.29.
- UN Regulation No. 156 (UN R156) — *Software Update and Software Update Management System (SUMS)*, UNECE WP.29.

## 11. Last-Verified Date

`2026-12-23`

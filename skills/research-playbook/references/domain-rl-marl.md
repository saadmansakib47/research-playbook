# Domain Guide: Reinforcement Learning & Multi-Agent RL (RL / MARL)

Load alongside [`../SKILL.md`](../SKILL.md) and [`./statistics.md`](./statistics.md) for single-agent RL, offline RL, safe RL, and multi-agent RL projects. Combine with other domain guides when applicable (e.g., `domain-vehicular.md` + `domain-security.md`).

---

## 1. Scope

Empirical research involving sequential decision-making under uncertainty: policy gradient / actor-critic methods, value-based RL, model-based RL, offline RL, safe/constrained RL, and cooperative/competitive/mixed multi-agent RL (MARL).

## 2. Venues

Examples to consider (always read the **current CFP** before targeting — do not reuse rules from prior editions):
- General ML/AI: NeurIPS, ICML, ICLR, AAAI, IJCAI
- RL / Agents / Robotics: RLC, AAMAS, CoRL, RSS, JAAMAS, JMLR, TMLR
- Domain-coupled venues: IEEE T-ITS, IEEE T-DSC, VEHITS, etc., when the primary contribution is applied systems/security/vehicular.

## 3. Standard Datasets / Simulators

- Single-agent: Gymnasium environments, MuJoCo, DeepMind Control Suite, Atari (ALE), Procgen, D4RL / Minari (offline RL).
- Multi-agent: PettingZoo, SMAC / SMACv2, Melting Pot, Google Research Football, Multi-Agent Particle Environments (MPE), VMAS, custom domain simulators.
- Pin exact simulator, physics-engine, and wrapper versions (and note rendering/determinism flags).

## 4. Required Baselines

- **Trivial heuristics first:** random policy, greedy/myopic rule, fixed/sequential schedule, or domain-standard non-learning controller (run *before* long training sweeps).
- **Strong canonical RL/MARL baselines:** e.g., PPO, SAC, TD3, DQN (single-agent); IPPO, MAPPO, QMIX, MADDPG (multi-agent), matched in **parameter/critic capacity** and **tuning budget** (search ranges, trials, and selection rule reported).
- **Ablations:** remove or disable each claimed component (e.g., safety layer, communication module, shaping term, centralized critic) and test under identical splits and budgets.
- **Oracle / upper bound** (when tractable) to contextualize headroom.

## 5. Metrics

- **Run-level uncertainty (never bare point estimates):** `Mean ± SD`, **Interquartile Mean (IQM)** with hierarchical/stratified bootstrap `95% CI` (e.g., `B = 10,000`), and **performance profiles** across tasks/scenarios.
- **Statistical unit:** Independent training run (seed) — *not* evaluation episodes or environment steps.
- **Safety / constraint outcomes:** Exact **Clopper–Pearson `95% CI`** for failure, crash, or constraint-violation rates (`k / n` reported explicitly).
- **Sample efficiency & compute:** Learning curves vs. environment steps *and* wall-clock/compute budget.
- **Generalization:** Zero-shot / out-of-distribution (OOD) performance on **held-out scenarios**, maps, layouts, or agent counts.
- **MARL-specific:** Coordination/communication overhead, credit-assignment or role-specialization diagnostics (e.g., JSD / `χ²`), and scalability with `N` agents.

## 6. Common Pitfalls

- **Few-run point estimates:** Drawing conclusions from 3–5 seeds with mean/median only (the "statistical precipice").
- **Pseudoreplication:** Pooling episodes across seeds as independent observations instead of using run-level aggregation or hierarchical bootstrap.
- **Reward hacking & shaping leakage:** Agents exploiting proxy rewards or termination loopholes instead of solving the task; always audit raw task success/safety metrics alongside shaped return.
- **Train/eval leakage:** Evaluating on the same maps, seeds, or procedural layouts seen during training; keep **train**, **dev**, and **final test** scenarios strictly disjoint.
- **Unfair baselines & capacity mismatches:** Comparing a heavily tuned proposed method against default-tuned baselines or giving one method a larger critic/observation window.
- **Silent RL bugs:** Missing optimizer parameters (e.g., custom feature extractors), wrong wrapper order (`VecNormalize(VecMonitor(env))`), nondeterministic dict ordering, or bijective ID leakage (`N_agents == N_types`).
- **Cherry-picked checkpoints or seeds:** Reporting best-checkpoint-on-test instead of a fixed evaluation protocol selected on **dev**.

## 7. Ethics

- Document safety implications when policies are framed for physical systems (robotics, vehicles, critical infrastructure), including failure modes under distribution shift and sim-to-real gaps.
- Avoid overstating safety guarantees from empirical RL tests alone — distinguish empirical constraint satisfaction from formal verification.
- Check compute/energy footprint for large distributed RL sweeps.

## 8. Artifact Expectations

- Code for environment, wrappers, training, deterministic evaluation, and statistical analysis with pinned dependency lockfiles.
- Exact configs, CLI commands, random seed lists (train / dev / final test), and hardware/software specs.
- Raw per-seed, per-episode evaluation logs (immutable) plus scripts that regenerate every table, CI, and figure.
- Released checkpoints (where storage and venue policy allow) and a clean-machine smoke test.

## 9. Pre-Submission Checklist

- [ ] Statistical unit is the independent training run (seed); hierarchical/stratified bootstrap used for nested episodes.
- [ ] Run-level uncertainty intervals (IQM + 95% CI, Clopper–Pearson for failures) and performance profiles reported.
- [ ] Train, dev, and final test scenarios/seeds are strictly disjoint; code freeze followed before opening final test.
- [ ] Trivial heuristics and well-tuned standard RL/MARL baselines included with matched budgets and capacities.
- [ ] Raw unshaped task/safety metrics reported alongside training reward to rule out reward hacking.
- [ ] Silent-bug audit passed (optimizer reachability, wrapper/logging order, ablation flag reachability, confound isolation).
- [ ] OOD / held-out scenario generalization evaluated and sim-to-real limits disclosed.
- [ ] All tables and plots generated directly from immutable result JSONs.

## 10. Sources

- Agarwal, R., Schwarzer, M., Castro, P. S., Courville, A., & Bellemare, M. G. (2021). *Deep Reinforcement Learning at the Edge of the Statistical Precipice*. NeurIPS 2021 (Outstanding Paper Award). [arXiv:2108.13264](https://arxiv.org/abs/2108.13264)
- `rliable` evaluation library: [github.com/google-research/rliable](https://github.com/google-research/rliable)

## 11. Last-Verified Date

`2026-12-23`

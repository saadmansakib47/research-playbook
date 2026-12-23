# Domain Guide: Deep Learning (`DRAFT`)

> **Status: `DRAFT`** — Starter checklist awaiting review by a domain practitioner. Verify venue rules, baselines, and citations directly before use.

Load alongside [`../SKILL.md`](../SKILL.md) and [`./statistics.md`](./statistics.md) for neural architecture, representation learning, optimization, pretraining/fine-tuning, or scaling research. Combine with modality guides (`domain-cv.md`, `domain-genai-agents.md`, `domain-rl-marl.md`) as needed.

---

## 1. Scope

Empirical research proposing or evaluating neural architectures, training objectives, optimizers, regularization/normalization methods, transfer learning, distillation, quantization, or scaling behavior.

## 2. Venues

Examples to consider (always read the **current CFP** before targeting — do not reuse rules from prior editions):
- NeurIPS, ICML, ICLR, AAAI, IJCAI, JMLR, TMLR, IEEE TPAMI.

## 3. Standard Datasets / Simulators

- Standard domain benchmarks appropriate to the claimed contribution (avoid toy-only validation when claiming general-purpose gains).
- Record exact dataset version, split checksums, augmentation pipeline, and **pretrained-checkpoint source/version/pretraining corpus** (if used).

## 4. Required Baselines

- **Simple / canonical baselines:** standard well-established architecture (e.g., ResNet, Transformer, MLP) trained under the *same* recipe.
- **Controlled ablations:** remove/swap one component at a time (architecture block, loss term, schedule, augmentation, optimizer trick) holding everything else fixed.
- **Compute-parity baselines:** compare models at matched FLOPs, parameter count, or training wall-clock/token budget.

## 5. Metrics

- Task-primary metric(s) across **multiple independent training seeds** (report `Mean ± SD` or IQM + bootstrap `95% CI`; define training run as the statistical unit).
- Efficiency & compute cost: parameter count, FLOPs/MACs, peak VRAM, training/inference throughput and wall-clock time on stated hardware.
- Convergence stability (learning curves, failed/diverged seed counts).

## 6. Common Pitfalls

- **Missing or confounded ablations:** bundling 4 changes together and attributing gains to the headline idea without isolating each component.
- **Compute/parameter disparity:** comparing a larger or longer-trained model against a smaller/shorter baseline without compute-parity plots or controls.
- **Pretrained-weight confounds:** comparing a model initialized from stronger/larger/different pretrained weights (or unknown overlap with test data) against a scratch or weaker-pretrained baseline.
- **Recipe cherry-picking:** tuning LR, weight decay, warmup, and augmentations heavily for the proposed model while leaving baselines on sub-optimal recipes.
- **Single-seed reporting** in high-variance regimes (or hiding diverged runs).
- **Silent DL bugs:** frozen/unregistered parameters, wrong train/eval mode (dropout/BatchNorm), gradient accumulation scaling bugs, precision/overflow issues.

## 7. Ethics

- Report total compute budget (GPU type, GPU-hours) and estimated environmental/energy impact for large runs.
- Document pretrained-model licenses, known biases, and potential misuse of released weights.

## 8. Artifact Expectations

- Exact architecture, optimizer, scheduler, precision (FP32/FP16/BF16), batch size, augmentation, and seed configs.
- Pinned PyTorch/JAX/CUDA/cuDNN versions and deterministic flags noted.
- Clean-machine smoke test and released code/configs/model card (plus checkpoints where policy/storage allow).

## 9. Pre-Submission Checklist

- [ ] **Single-change ablations** isolate every claimed component.
- [ ] **Compute parity** reported (params, FLOPs, training steps/epochs, wall-clock, GPU type).
- [ ] **Pretrained-weight confounds** disclosed and matched (same backbone/checkpoint or scratch comparison).
- [ ] Multiple independent seeds reported with run-level uncertainty intervals (no hidden diverged runs).
- [ ] Optimizer reachability, eval-mode flags, and mixed-precision checks verified.
- [ ] Licenses, model card, and compute footprint documented.

## 10. Sources

- *Pending practitioner review — add and verify primary references directly before promoting from `DRAFT`.*

## 11. Last-Verified Date

`DRAFT — unverified (drafted 2026-12-23)`

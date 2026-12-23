# Domain Guide: Computer Vision (`DRAFT`)

> **Status: `DRAFT`** — Starter checklist awaiting review by a domain practitioner. Verify venue rules, baselines, and citations directly before use.

Load alongside [`../SKILL.md`](../SKILL.md) and [`./statistics.md`](./statistics.md) for image, video, 3D vision, detection, segmentation, medical imaging, or multimodal vision research.

---

## 1. Scope

Empirical research on image classification, object detection, semantic/instance segmentation, tracking, pose/depth/3D reconstruction, video understanding, generative imaging, and domain-specific vision (e.g., medical, satellite, driving).

## 2. Venues

Examples to consider (always read the **current CFP** before targeting — do not reuse rules from prior editions):
- CVPR, ICCV, ECCV, WACV, BMVC, MICCAI (medical), IEEE TPAMI, IJCV, IEEE TIP.

## 3. Standard Datasets / Simulators

- Task-matched public benchmarks (with exact version/release, annotations, and official split files verified).
- **Split audit:** verify whether splits are grouped by **subject/patient, scene, camera, location, or video** — never randomly split frames from the same video or scans from the same person across train and test.
- Run **near-duplicate / perceptual-hash checks** across train, dev, and final test.

## 4. Required Baselines

- Simple/classical baselines where relevant, plus strong current vision architectures trained/fine-tuned under the **same backbone, input resolution, pretraining source, and augmentation recipe**.
- Single-change ablations isolating architecture, loss, resolution, multi-scale inference, or test-time augmentation (TTA).

## 5. Metrics

- Task-appropriate overall *and* **per-class metrics** (macro/weighted F1, per-class AP/mAP, per-class IoU/Dice, calibration, boundary metrics as relevant) — never hide rare-class collapse inside an aggregate average.
- Operational metrics: input resolution, params, FLOPs, latency/FPS, and VRAM on stated hardware.
- Multi-seed / multi-fold uncertainty intervals where compute permits (and disclose honestly if limited).

## 6. Common Pitfalls

- **Frame/subject/scene leakage:** randomly splitting correlated frames from the same video, burst capture, camera, or patient across train and test.
- **Near-duplicates:** identical, cropped, recompressed, or augmented duplicates appearing in both train and test.
- **Hiding per-class collapse:** reporting only micro-accuracy or overall mAP while rare/critical classes fail badly.
- **Resolution / augmentation / pretraining mismatch:** comparing a higher-resolution, TTA-enabled, or differently pretrained model against weaker baselines.
- **Cherry-picked qualitative grids:** showing only flattering visual examples without representative failure cases.

## 7. Ethics

- Verify dataset **consent, privacy, licensing, and retractions** (especially for face, street-view, surveillance, and medical datasets).
- Obtain IRB/ethics approval for human/clinical data and de-identify DICOM/EXIF metadata.
- Assess dual-use risks (surveillance, deepfakes, medical misdiagnosis claims).

## 8. Artifact Expectations

- Exact split manifests (grouped by subject/scene/video), duplicate-check script, augmentation config, resolution, pretrained checkpoint ID, and evaluation scripts (e.g., exact COCO/IoU implementation).
- Both quantitative scripts and reproducible qualitative visualization scripts (including failure cases).

## 9. Pre-Submission Checklist

- [ ] **Splits grouped by subject / scene / camera / video** (no intra-group leakage).
- [ ] **Near-duplicate check** run between train, dev, and final test.
- [ ] **Per-class metrics** (plus rare-class / failure analysis) reported alongside aggregates.
- [ ] Input resolution, pretraining source, augmentations, and TTA matched or disclosed across baselines.
- [ ] Representative **failure cases** included alongside qualitative successes.
- [ ] Dataset consent, privacy, licensing, and retraction status checked.

## 10. Sources

- *Pending practitioner review — add and verify primary references directly before promoting from `DRAFT`.*

## 11. Last-Verified Date

`DRAFT — unverified (drafted 2026-12-23)`

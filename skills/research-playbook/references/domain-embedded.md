# Domain Guide: Embedded, Edge & Real-Time Systems (`DRAFT`)

> **Status: `DRAFT`** — Starter checklist awaiting review by a domain practitioner. Verify venue rules, baselines, and citations directly before use.

Load alongside [`../SKILL.md`](../SKILL.md) and [`./statistics.md`](./statistics.md) for microcontroller (MCU), edge AI, RTOS, FPGA, bare-metal, real-time, or hardware-in-the-loop (HIL) research. Combine with `domain-vehicular.md` or `domain-security.md` when applicable.

---

## 1. Scope

Empirical research targeting resource-constrained, real-time, or embedded compute platforms: inference optimization, quantization/pruning on edge devices, RTOS scheduling, firmware/OTA systems, sensor-node protocols, energy harvesting, and hardware-accelerated systems.

## 2. Venues

Examples to consider (always read the **current CFP** before targeting — do not reuse rules from prior editions):
- RTSS, RTAS, EMSOFT, SenSys, IPSN, DAC, DATE, CODES+ISSS, ASPLOS, EuroSys, IEEE TCAD, ACM TECS, IEEE Embedded Systems Letters.

## 3. Standard Datasets / Simulators

- Standard target hardware classes documented precisely: exact **chip/board revision, clock frequency, CPU/NPU/FPGA specs, SRAM/Flash/DRAM size, OS/RTOS version, compiler + optimization flags**.
- Simulation/emulation (e.g., Renode, QEMU, gem5) may supplement prototyping, **not** silently replace **real hardware measurements** for timing/energy claims.

## 4. Required Baselines

- **On-device naive/unoptimized baseline** (e.g., reference firmware, FP32/standard library runtime) on the *exact same board*.
- **Standard embedded/edge baselines:** established RTOS schedulers, standard lightweight runtimes (e.g., TFLite Micro, CMSIS-NN, ONNX Runtime, TensorRT), or classical algorithms with matched accuracy/resource constraints.
- **Ablations:** separate gains from algorithmic change, quantization/pruning, compiler flags, and hardware-specific kernels.

## 5. Metrics

- **Latency:** mean/median **plus tail percentiles (p95/p99)** and **worst-case execution / response time (WCET / WCRT)** — never report averages alone for real-time claims.
- **Memory:** static **Flash/ROM** (code + weights/constants) and **peak SRAM/RAM** (including stack/heap/arena), measured from linker map / runtime instrumentation.
- **Energy & power:** energy per inference/operation (mJ/µJ), average & peak power (mW/W), measured with stated hardware setup.
- **Task quality:** accuracy/utility delta vs. full-precision or unconstrained baseline.
- **Repeated runs** reporting variance across trials (and noting thermal throttling/cold-start vs. steady-state).

## 6. Common Pitfalls

- **Proxy-only claims (no real hardware):** reporting desktop CPU/GPU latency, FLOPs, or parameter counts as evidence of real-time embedded performance.
- **Missing worst-case timing:** reporting mean latency while ignoring tail jitter, cache misses, interrupts, garbage collection, or WCET bounds.
- **Incomplete memory accounting:** reporting model weight size while omitting activations, tensor arena, runtime overhead, or stack usage.
- **Undocumented measurement setup:** omitting board revision, ambient/thermal state, clock/DVFS governor, power-rail tap point, oscilloscope/power-analyzer model, sampling rate, and warmup runs.
- **Compiler/library asymmetry:** compiling the proposed method with `-O3`/SIMD intrinsics while leaving baselines unoptimized.

## 7. Ethics

- Clearly disclose safety limitations for real-time, automotive, medical, or industrial control deployments — empirical timing tests do not replace formal WCET proofs or safety certification.
- Follow responsible disclosure for hardware, firmware, or side-channel vulnerabilities.

## 8. Artifact Expectations

- Exact hardware bill of materials (board, MCU/SoC revision, sensors, measurement instrument), wiring/measurement schematic, firmware build instructions, compiler version & flags, linker map summary, and reproducible benchmark harness.
- Immutable raw timing/power traces plus scripts computing percentiles, energy, and plots.

## 9. Pre-Submission Checklist

- [ ] Evaluated on **real target hardware** (simulations clearly separated if used).
- [ ] **Latency** reported with distribution + tail (**p95/p99**) and **worst-case timing** where real-time is claimed.
- [ ] **Memory** includes full Flash/ROM and peak SRAM/RAM (not just weight size).
- [ ] **Energy/power** measured with documented **measurement setup** (instrument, sampling rate, tap point, rails included, idle baseline).
- [ ] Compiler version, optimization flags, clock/DVFS settings, and warmup protocol matched across baselines.
- [ ] Repeated trials reported with variance; thermal throttling checked.

## 10. Sources

- *Pending practitioner review — add and verify primary references directly before promoting from `DRAFT`.*

## 11. Last-Verified Date

`DRAFT — unverified (drafted 2026-12-23)`

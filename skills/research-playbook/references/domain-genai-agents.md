# Domain Guide: Generative AI, LLMs & Agents (`DRAFT`)

> **Status: `DRAFT`** — Starter checklist awaiting review by a domain practitioner. Verify venue rules, baselines, and citations directly before use.

Load alongside [`../SKILL.md`](../SKILL.md) and [`./statistics.md`](./statistics.md) for LLM, RAG, prompting, fine-tuning, evaluation, or tool-using AI agent research.

---

## 1. Scope

Empirical research involving foundation models, large language/multimodal models, retrieval-augmented generation (RAG), alignment/post-training, prompting methods, automated evaluation, and multi-step tool-using agents.

## 2. Venues

Examples to consider (always read the **current CFP** before targeting — do not reuse rules from prior editions):
- ACL, EMNLP, NAACL, NeurIPS, ICML, ICLR, COLM, KDD, SIGIR, AAMAS, TACL.

## 3. Standard Datasets / Simulators

- Task-matched benchmarks (QA, coding, reasoning, RAG, safety, tool-use, web/OS agent environments).
- **Mandatory contamination check:** verify whether benchmark items or test splits may have leaked into model pretraining/post-training data (and disclose unknowns for closed models).
- Pin exact benchmark version, subset, split, retrieval index snapshot, and sandbox/tool versions.

## 4. Required Baselines

- **Simple baselines first:** zero-shot direct prompting, simple few-shot, naive RAG, or single-step baseline before complex agent loops.
- **Comparable frontier/open baselines:** evaluate with matched model family/size, decoding settings, context window, tool access, and **cost/token/step budget**.
- **Ablations:** remove memory, reflection, reranking, tools, or multi-agent roles individually to prove each adds value beyond extra inference tokens.

## 5. Metrics

- Task accuracy / pass@k / F1 / exact match / task-completion rate across **repeated runs** (report variance, not a single greedy or single-sample run when decoding is stochastic).
- **Cost vs. accuracy / Pareto trade-off:** input/output tokens, API cost (\$), latency, tool calls, and retry counts per solved task.
- **Human-grounded evaluation:** when using an **LLM-as-a-judge**, measure and report **agreement against human annotators** (e.g., Cohen's `κ` / Krippendorff's `α` / confusion matrix) and watch for position/verbosity/self-preference biases.
- **Failure taxonomy:** categorize errors from direct **trajectory inspection** (planning, tool error, hallucination, context truncation, loop/timeout, safety refusal).

## 6. Common Pitfalls

- **Unpinned model versions:** reporting `"GPT-4"` or `"Claude"` without **exact model ID/snapshot and access date** (closed APIs change silently).
- **Unreported prompts & decoding:** omitting exact system/user prompts, few-shot examples, temperature, top-p, max tokens, and tool schemas.
- **Single-run evals:** ignoring stochastic variance across repeated runs/seeds.
- **Benchmark contamination:** treating scores on public benchmarks as pure generalization without contamination checks or fresh held-out evaluations.
- **Unvalidated LLM-as-a-judge:** trusting an LLM judge without checking agreement against human labels or controlling judge biases.
- **Ignoring inference cost:** claiming an agent beats a baseline while quietly spending 10× more tokens/calls/dollars.
- **Skipping trajectory inspection:** reporting aggregate pass rates without manually auditing failed and "passing" trajectories for reward/grading hacks.

## 7. Ethics

- Document safety/red-teaming risks, prompt-injection or misuse surfaces, privacy of user prompts/data sent to external APIs, and licenses/terms of API providers.
- Disclose AI-assisted writing/coding per the venue's **current** AI-assistance policy.
- Respect API budgets and ask before running paid/large sweeps.

## 8. Artifact Expectations

- Exact **model IDs/snapshots, access dates**, provider settings, decoding hyperparameters, and full **prompt templates**.
- Exact tool schemas, sandbox versions, retrieval corpus snapshot, and token/cost logs.
- Raw immutable model outputs & **agent trajectories** (redacted if containing sensitive data) plus human-annotation rubric and agreement scripts (when LLM judge is used).

## 9. Pre-Submission Checklist

- [ ] **Exact model versions/snapshots and evaluation dates** recorded (no vague labels).
- [ ] Full prompts, tool definitions, and decoding parameters archived/reported.
- [ ] **Repeated runs** executed and run-to-run variance / uncertainty intervals reported.
- [ ] **Data contamination** risk checked and disclosed.
- [ ] **LLM-as-a-judge** validated against human annotations (agreement + bias controls).
- [ ] **Cost vs. accuracy** (tokens, API cost, latency, tool calls) reported alongside task performance.
- [ ] Manual **trajectory inspection** completed on a sample of successes and failures.

## 10. Sources

- *Pending practitioner review — add and verify primary references directly before promoting from `DRAFT`.*

## 11. Last-Verified Date

`DRAFT — unverified (drafted 2026-12-23)`

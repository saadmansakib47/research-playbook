# Submission, Artifact & Post-Submission Guide

Detailed guidance for CFP compliance, citation hygiene, double-blind anonymity, AI disclosure, artifact release, and the post-submission lifecycle (rebuttal, rejection revision, camera-ready). Load alongside [`../SKILL.md`](../SKILL.md) during **Phase 4** (and revisit Phase 1 step 3 rules).

---

## 1. Current-CFP Compliance Sweep

Always read the **current year's Call for Papers (CFP)** — never reuse rules from prior editions.

Verify right before submission:
- [ ] Track, page limit (body vs. references vs. appendix), and margin/font rules obeyed.
- [ ] Abstract word limit and total character limit (if any) satisfied.
- [ ] No float-only trailing pages; clean spacing between stacked floats and captions.
- [ ] Dual-submission and preprint (e.g., arXiv) policies respected.
- [ ] Exact deadline confirmed in **both AoE and local timezone**.

## 2. Citation & Bibliography Hygiene

- [ ] Final **novelty re-check** executed against recent papers/preprints.
- [ ] Every source **opened and verified directly** (never cited from memory).
- [ ] Every cited paper actually supports its attached claim.
- [ ] Venue, year, volume, pages, and DOI checked for accuracy.
- [ ] Capitalization protected in BibTeX (`{PPO}`, `{ISO}`, `{CAVs}`, `{UDS}`, `{LLM}`).

## 3. Double-Blind Anonymity Sweep (When Applicable)

- [ ] **Text & PDF search (`0` matches):** author names, emails, affiliations, lab/supervisor names, grant numbers, personal websites, GitHub handles/URLs, and internal paths.
- [ ] **PDF metadata cleared:** e.g., `\hypersetup{pdfauthor={}, pdfcreator={}, pdfproducer={}}`.
- [ ] **Self-citations in third person:** write *"Smith et al. [X] showed..."*, not *"In our previous work [X]..."*.
- [ ] **Anonymous filename:** e.g., `Venue_2027_Anonymous.pdf`.
- [ ] **Public repo policy check:** confirm whether keeping an existing public repo breaks venue anonymity rules.
  - Never switch a starred public repo to private (GitHub permanently deletes stars).
  - Where allowed, keep the code repo public *without* adding the new paper title/PDF, and push the manuscript to a **separate private repo** until acceptance/camera-ready.
- [ ] **External sites / dashboards:** keep GitHub Pages or project website links out of blind review PDFs.

## 4. AI-Assistance Disclosure

- Check the venue's **current** AI-assistance policy (allowed uses, prohibited uses, required heading/wording).
- Add the disclosure under the exact requested section/heading and obtain **co-author sign-off**.
- Confirm AI tools were *not* used to invent citations, experimental data, or unverified results.

## 5. Artifact Readiness & Archiving

- Test **clean-machine reproduction** (fresh venv/container, exact copy-paste commands from `README.md`).
- Include pinned dependencies, configs, seed splits, immutable raw logs (when legal/safe), and scripts that regenerate tables/figures.
- Prepare an **archived release with a DOI** (e.g., Zenodo) — respecting anonymity windows if double-blind.
- Apply a clear license (code + data) and include a `CITATION.cff` if appropriate.

## 6. Final Submission Execution

1. Upload the final PDF (and supplementary/artifact package if required).
2. **Preview inside the submission portal** — verify fonts, equations, links, margins, and page count after portal processing.
3. Confirm all co-author metadata, conflict-of-interest declarations, and form checkboxes are accurate.
4. Submit well before the AoE cutoff; verify the **confirmation email** and **record the Paper ID**.
5. Save an exact read-only copy of the submitted PDF and commit hash.

## 7. Post-Submission Lifecycle

### Rebuttal / Author Response
- Address every reviewer question directly and concisely, prioritized by severity.
- Back every clarification with **verified** runs, tables, citations, or statistical tests — **never fabricate or rush unverified numbers** under deadline pressure.
- If a new experiment is requested and feasible, clearly label it as a new run/response result and keep raw outputs immutable.
- Stay polite, factual, and calibrated; acknowledge genuine weaknesses rather than arguing defensively.

### Revision After Rejection
- Triage all reviewer comments into:
  1. **Valid methodological flaws** (must fix at root cause — e.g., leakage, weak baseline, underpowered stats).
  2. **Presentation / framing gaps** (clarity, missing ablations, overstated claims).
  3. **Venue mismatch / subjective preference** (re-target appropriately).
- Do not patch superficially — rerun experiments if code or evaluation changed, and update the pre-submission checklist before resubmitting.

### Camera-Ready
- Restore author metadata (`Authors.tex`), acknowledgments, and funding statements.
- Un-anonymize approved repository, dataset, website, and DOI-backed artifact links.
- Integrate final reviewer-requested fixes and re-run automated checks (tables/figures/references).
- Complete copyright/licensing forms, verify final portal PDF proof, and archive the camera-ready PDF and release tag.

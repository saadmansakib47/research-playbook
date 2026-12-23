# Literature Protocol & Gap Analysis Guide

Detailed guidance for running a systematic, auditable literature review and gap analysis. Load alongside [`../SKILL.md`](../SKILL.md) during **Phase 1** (domain survey, RQ scoping, related-work matrix) and again in **Phase 4** (pre-submission novelty re-check and citation verification).

---

## 1. Search Protocol & Log

Record every search so collaborators (and your future self) can verify coverage and rerun the survey before submission:

- **Databases / sources:** e.g., Google Scholar, IEEE Xplore, ACM Digital Library, DBLP, Semantic Scholar, arXiv, USENIX, PMLR, OpenReview.
- **Time window:** prioritize the last **2–4 years** at top venues to capture the true SOTA, plus seminal foundational papers regardless of age.
- **Search log table:** record `Date | Source | Exact query string | Filters (year/venue) | Hits | Screened | Included`.
- **Snowballing:** perform backward snowballing (references of key papers) and forward snowballing ("cited by" recent papers).

## 2. Inclusion & Exclusion Rules

Write explicit criteria *before* curating the final list to avoid cherry-picking:

- **Include:** peer-reviewed venue/journal papers (and clearly marked recent preprints if directly competitive), matching the target problem/system/threat model, with verifiable methodology and evaluation.
- **Exclude:** papers outside scope, duplicate/superseded versions (keep the archival version when published), blog posts or unverified summaries as evidence for technical claims.
- Record **reason for exclusion** for borderline papers so you can answer "Why didn't you compare against X?" in review or rebuttal.

## 3. Related-Work Matrix

Maintain a structured table comparing the closest prior works along consistent axes (never summarize papers only in isolated prose):

| Paper (Venue, Year) | Problem / Setting | Method | Baselines & Datasets/Sim | Key Metric & Uncertainty | Limitations / Gaps |
| :--- | :--- | :--- | :--- | :--- | :--- |
| ... | ... | ... | ... | ... | ... |

Good gap columns to track: missing ablations, unverified assumptions, confounds, scaling limits, weak/unfair baselines, lack of uncertainty intervals, missing threat/safety model, or unaddressed sim-to-real gaps.

## 4. Citation Verification Rule

- **Open and read the actual source** (PDF / publisher page / official standard) before citing it.
- **Never cite from memory** or trust an AI-generated citation string without checking it directly.
- Verify that the cited paper **actually supports the specific sentence** where it is cited — not merely a similar keyword.
- Confirm exact metadata: authors, title, venue, year, volume/issue/pages, DOI/URL, and correct BibTeX capitalization braces (e.g., `{PPO}`, `{ISO}`, `{CAVs}`, `{UDS}`).

## 5. Pre-Submission Novelty Re-Check

Right before finalizing the manuscript (Phase 4):

1. Re-run the saved queries from your search log filtered to the period since your initial survey (including arXiv and newly published proceedings).
2. Check if any newly published paper closes your gap, introduces a stronger baseline, or invalidates a novelty claim.
3. Update the related-work matrix, calibrate novelty language honestly, and cite relevant new work.

## 6. Checklist

- [ ] Search log recorded with exact queries, databases, dates, and filters.
- [ ] Inclusion/exclusion rules written before finalizing the survey.
- [ ] Structured related-work matrix built comparing closest competitors across shared axes.
- [ ] Notation and acronyms audited against base paper(s) to prevent symbol collisions.
- [ ] Every citation opened and verified directly against the claim it supports.
- [ ] Pre-submission novelty re-check executed and logged.

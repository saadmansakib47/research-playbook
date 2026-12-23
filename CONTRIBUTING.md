# Contributing

Thank you for helping improve `research-playbook`.

## Principles

1. **One router skill:** Keep core workflow and routing in `skills/research-playbook/SKILL.md`. Do not create overlapping sibling skills.
2. **Flat references:** Place all reference files directly inside `skills/research-playbook/references/` (one level deep).
3. **Standard domain template:** Every `domain-*.md` file must follow the same structure:
   - Scope
   - Venues
   - Standard datasets / simulators
   - Required baselines
   - Metrics
   - Common pitfalls
   - Ethics
   - Artifact expectations
   - Pre-submission checklist
   - Sources
   - Last-verified date
4. **Mark unreviewed domains as `DRAFT`:** Label new domain guides `DRAFT` at the top until reviewed by someone with hands-on experience in that area.
5. **Verify sources:** Open and verify every cited standard, paper, or venue rule directly — never cite from memory.
6. **Test scripts:** Every script added under `skills/research-playbook/scripts/` must include automated unit tests.

## Workflow

- Make small, surgical commits with clear Conventional Commits messages (`feat(...)`, `fix(...)`, `docs(...)`, `chore(...)`).
- Update `CHANGELOG.md` under `[Unreleased]` for user-visible changes.
- Update the routing table in `skills/research-playbook/SKILL.md` when adding, renaming, or changing the status of a reference file.

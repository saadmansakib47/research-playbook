# research-playbook

A reusable, end-to-end **Research-to-Submission Playbook** packaged as both a human-readable guide and an [Antigravity](https://antigravity.google) agent skill (`SKILL.md`).

Distilled from empirical AI/systems/security research workflows, including `MA-ReLES-OTA` (`VEHITS_2027_103`).

## Contents

- [`SKILL.md`](./SKILL.md) — Full 4-phase workflow, pre-flight audit gates, statistical battery, diagnostic interpretation guardrails, manuscript/Reviewer-#2 checklist, and repository best practices.

## Using It as a Human Guide

Open [`SKILL.md`](./SKILL.md) at the start of any new research project and follow Phases 1–4 as a living checklist.

## Using It as an Antigravity Skill

Copy or symlink this folder into either:
- **Global (all projects on your machine):** `~/.gemini/config/skills/research-playbook/`
- **Single workspace (shared with collaborators):** `<project>/.agents/skills/research-playbook/`

Once placed there, Antigravity automatically discovers `SKILL.md` and loads it on demand whenever you start a new research project, audit an experiment pipeline, or prepare a submission.

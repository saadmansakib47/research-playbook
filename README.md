# research-playbook

A reusable, end-to-end **Research-to-Submission Playbook** packaged as both a human-readable guide and an [Antigravity](https://antigravity.google) router skill (`skills/research-playbook/SKILL.md`).

Distilled from empirical AI/systems/security research workflows, including `MA-ReLES-OTA` (`VEHITS_2027_103`).

## Repository Structure

```text
research-playbook/
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CITATION.cff
├── AGENTS.md
└── skills/
    └── research-playbook/
        ├── SKILL.md        # Core 4-phase workflow, safety rules & routing table
        ├── references/     # Flat, one-level-deep phase & domain guides
        ├── assets/         # Reusable templates (prereg, run matrix, claims, etc.)
        ├── scripts/        # Verification & export scripts with tests
        └── evals/          # Test prompts & expected behaviors
```

## Using It as a Human Guide

Open [`skills/research-playbook/SKILL.md`](./skills/research-playbook/SKILL.md) at the start of any new research project and follow Phases 1–4 as a living checklist. Load domain references from `skills/research-playbook/references/` as needed (multiple domains can be combined, e.g. security + vehicular).

## Using It as an Antigravity Skill

Copy or symlink `skills/research-playbook/` into either:
- **Global (all projects on your machine):** `~/.gemini/config/skills/research-playbook/`
- **Single workspace (shared with collaborators):** `<project>/.agents/skills/research-playbook/`

Once placed there, Antigravity automatically discovers `SKILL.md` and loads it on demand whenever you start a new research project, audit an experiment pipeline, or prepare a submission.

## Contributing & Citation

See [`CONTRIBUTING.md`](./CONTRIBUTING.md) for guidelines on adding references, domain guides, templates, scripts, and evals. To cite this repository, see [`CITATION.cff`](./CITATION.cff).

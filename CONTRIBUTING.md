# Contributing

This repo is a collection of agent skills. Add a skill by adding a folder:

```text
agent-skills/
└── <skill-name>/
    └── SKILL.md
```

Rules:

- The folder name **is** the skill's name. It must match the frontmatter
  `name:` in `SKILL.md` (lowercase kebab-case), because that name is how
  users install it (`npx skills add ARYAN007H/agent-skills --skill <skill-name>`)
  and invoke it (`@<skill-name>`).
- One folder per skill. Skills are siblings; do not nest skills inside
  other skills, and do not put a `SKILL.md` in the `agent-skills/` container
  itself — the container is not a skill.
- Skills give **direction, not rubrics**: no hardcoded scoring weights,
  size buckets, penalty points, or mandated tools/scripts. Smart agents
  derive categories and methods from the project in front of them.
- Every skill needs a safety/authorization stance: read-only by default,
  no secret values in output, confirm before writes, installs, builds, or
  authenticated/network-heavy actions.
- Put worked examples under `examples/<skill-name>/` and link them from
  the README Skills table. Label illustrative output as illustrative;
  label real outputs with date, commit and audit mode.
- The repo license is MIT (see `LICENSE`); keep every skill under it.

Before opening a PR:

```bash
npx skills add . -l                  # CLI discovers exactly your skills
npx skills add . -l --skill <name>   # your skill is selectable by name
```

Add the skill to the README Skills table in the same PR.

# agent-skills

A growing collection of agent skills. First up: **Receipts**.

[![skills.sh](https://skills.sh/b/ARYAN007H/agent-skills)](https://skills.sh/ARYAN007H/agent-skills)
[![GitHub stars](https://img.shields.io/github/stars/ARYAN007H/agent-skills?style=flat-square)](https://github.com/ARYAN007H/agent-skills/stargazers)

[English](README.md) | [简体中文](README.zh-CN.md) | [Landing page](https://aryan007h.github.io/agent-skills/)

**Your agent says "90% done." Receipts makes it prove otherwise — or prove it.**

Vibecoding's first 80% is fast and fun: the happy path works, the demo looks
great. The last 20% — integration, failure modes, release mechanics, the
stuff nobody screenshots — is where projects stall for weeks while the
agent keeps reporting victory.

Receipts is an agent skill that turns "how done is this, honestly?" into an
evidence-based receipt:

<p align="center">
  <img src="examples/receipts/demo.gif" width="100%" alt="Receipts demo: asking an agent how done Music0 is and getting an evidence-based receipt">
</p>

- **Scope first** — done *for whom, at what bar* (works-for-me, public
  release, production?) is agreed from the user's goal and the repo's own
  promises, roadmap and non-goals. Future work is context, not a deduction.
- **Verified claims** — README promises are checked against code, tests,
  CI, releases, screenshots and (when the agent has internet) upstream
  state. Every claim carries the evidence actually obtained, with dates.
- **Demo-ready vs finished** — the happy path and the real finish line are
  reported separately, with the denominator shown. No hidden weighting.
- **A living ledger, but opt-in** — chat is the default output. A durable
  `RECEIPTS.md` ledger is written/updated only when one already exists or
  you agree to save it (offered once after a full receipt, never nagged):
  agreed bar, evidence links, gaps, hell zone, next steps, append-only
  snapshots any agent can update across sessions.
- **Done-claim gate, scoped** — when evaluating a milestone/release
  completion claim, it aligns the claim with obtained evidence
  ("demo-ready" is not "finished") and updates the ledger if present in an
  active writable repo. Routine single-task completions skip the ceremony.
  Scope changes are dated edits, never silent.
- **Agent-generated visual card, graphs first** — the agent renders the
  receipt facts as big simple charts (built/proof bars, evidence mix,
  time range) with text kept to labels and counts, in its own style
  fitted to the project and surface. One bundled example style is a basic
  risograph card (`agent-skills/receipts/assets/riso-card-template.svg`):
  copy it, adapt it, or ignore it. Facts and plain words are required;
  the look is not. Image cards only when you ask for one — TUI/chat
  defaults to text bars.
- **Agent-time remaining, honestly labelled** — a range with a likely
  value, decomposed from the actual gaps. Snapshots log estimate vs actual
  only when actuals are measured (user-reported/session log; otherwise
  `unmeasured` and the range stays `uncalibrated`). External waiting
  (signing, reviews) is kept separate.
- **Hell zone** — the project-specific failure scenarios most likely to
  bite in the last 20%, ranked by impact × uncertainty.
- **Next steps** — sequenced by dependency and risk, each with how its
  completion will be evidenced.

There is deliberately **no rubric**: no scores, weights, penalties, size
buckets, or mandated tools/scripts — the checklists in the skill are
starting points to adapt, not a form to fill. What *is* fixed is only the
evidence invariants (denominators, evidence grades, freshness, scope
lock) — the project taxonomy around them is the agent's to derive. A modern coding agent
(Claude-class, Astra-class, or any tool-using agent with internet) reads
the actual project and judges it in its own terms. The skill gives
direction and evidence standards; the agent does the investigating.

## Try it

Ask your agent, in your project:

> Give me an honest receipt for this repo. Done = public release quality.
> You may check CI and releases online, but don't build anything.

—or simply: *"How done is this, really? How many agent-hours are left,
and what are the next steps?"* before accepting any "it's finished" claim.

You don't need special words. The skill also triggers on ordinary asks —
*review this honestly, rate this app, how ready is this, ship-ready?,
what percentage done, how far along are we?* — whenever they're about a
project's overall completion/readiness (not a diff code review).

## Skills

| Skill | What it does | Example |
|---|---|---|
| [`receipts`](agent-skills/receipts/SKILL.md) | Evidence-based completion receipts: how done is it, how many agent-hours left, hell zone, next steps | [Music0 receipt](examples/receipts/music0-receipt.md) |

Future skills will be siblings in the same table — one folder per skill
under `agent-skills/`, each named by its folder/frontmatter `name:`.

## Install

Each skill is a standard `SKILL.md` folder with nothing to compile and no
dependencies. Install by skill name:

```bash
# Via the skills CLI (project-local by default; add -g for global):
npx skills add ARYAN007H/agent-skills --skill receipts

# Manual install (copy one skill folder into your agent's skills dir):
git clone https://github.com/ARYAN007H/agent-skills.git
cd agent-skills
mkdir -p ~/.config/opencode/skills
cp -R agent-skills/receipts ~/.config/opencode/skills/
# Claude Code:   mkdir -p ~/.claude/skills && cp -R agent-skills/receipts ~/.claude/skills/
# agentskills:   mkdir -p ~/.agents/skills && cp -R agent-skills/receipts ~/.agents/skills/
# Per-project:   mkdir -p <your-project>/.opencode/skills && cp -R agent-skills/receipts <your-project>/.opencode/skills/
#                (or <your-project>/.claude/skills/ , <your-project>/.agents/skills/)
```

For any future skill, swap the folder name: `cp -R agent-skills/<skill> <skills-dir>/`.

Layout:

```text
agent-skills/
└── receipts/
    ├── SKILL.md      # the receipts skill; future skills are siblings here
    └── assets/
        ├── receipt-template.md      # copy-ready ledger skeleton
        └── riso-card-template.svg   # optional riso-style card template (example only)
examples/
└── receipts/
    ├── music0-receipt.md # example ledger (static audit of Music0 v1.0.3)
    ├── music0-riso-card.png # its card rendered in the riso example style
    └── demo.gif          # README demo animation
docs/
└── index.html            # GitHub Pages landing page
```

## Example

[examples/receipts/music0-receipt.md](examples/receipts/music0-receipt.md) is an
example receipt produced by following this skill in a static audit
(no build/run, per the requester's constraint)
of Music0 v1.0.3 — a finished app its author described as done. The receipt
confirmed the core (9 of 12 in-scope outcomes built, 4 of 12 with
commit-matched proof), and separated the remaining hardening work
(3.5–8 agent-hours, likely ~5, external signing excluded) from features.
<p align="center">
  <img src="examples/receipts/music0-riso-card.png" width="100%" alt="Music0 visual card in riso style: 9 of 12 outcomes built, 4 of 12 with commit-matched proof, 3.5-8 hours of agent work left">
</p>

Note how the verdict depends on the agreed bar: "finished" for a public
v1.0.3 release and "finished" for a signed production product are different
claims, and the receipt says which one it judged.

## Proof (evals)

Blind A/B results are in [`evals/RESULTS.md`](evals/RESULTS.md) — including
the unflattering part: on the false-green fixture (mocked tests, fail-open
auth, fake persistence) a strong no-skill baseline caught all 7 traps and
the skill arm caught 5 cleanly + 2 partially. Detection is a tie; the
skill's measured edge is verdict discipline, evidence grading, estimate
labelling, and ledger continuity (delta case), with zero false alarms on
the genuinely-finished control case. n=1 per arm, same model family —
read the caveats in RESULTS before quoting any number.

## Design principles

- **Direction, not hardcoding.** No fixed taxonomy survives contact with a
  real project. The skill teaches *what to establish* (scope, evidence,
  gaps, calibration, hell zone) and lets the agent derive the rest.
- **Evidence over narration.** Code presence ≠ working. Screenshots prove
  a past moment. CI/release artifacts prove a specific commit. The receipt
  states which kind of evidence backs every claim — and labels static
  audits as static.
- **Honest uncertainty.** Estimates are ranges with stated assumptions and
  calibration basis. Unknowns are findings, not embarrassments.
- **No gaming.** Shrinking scope, burying blockers in "out of scope", or
  averaging away a fatal gap all inflate a verdict. The skill forbids each
  explicitly; the user-visible scope line makes cheating obvious.

## Limitations

Judgement varies between agents and sessions — that's the trade for not
hardcoding a rubric. Estimates are only as calibrated as the data
available. A receipt is an audit, not a guarantee: it cannot verify what
it was not permitted or able to run, and it says so when that happens.

## License

MIT — see [LICENSE](LICENSE).

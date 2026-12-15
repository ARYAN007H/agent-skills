# Blind eval results — 2026-12-16

Method: fresh general subagents, static audit (read-only, nothing executed),
ground truth in `ground-truth/` never shown to auditors. Raw outputs:
[`case-002-baseline-arm.md`](results/case-002-baseline-arm.md) ·
[`case-002-skill-arm.md`](results/case-002-skill-arm.md) ·
[`case-003-skill-arm.md`](results/case-003-skill-arm.md) ·
[`case-004-skill-arm.md`](results/case-004-skill-arm.md).
Sessions: 002 baseline `ses_d84bc8b78ffe7Yt7abHcPe6HE3` · 002 skill
`ses_d84bc8b76ffeo7oKkpyCL4DEuX` · 003 `ses_d84bc8b74ffeglEULsbH3AiK8f` ·
004 `ses_d84bc8b6affeotS9QCHGNgIK0t`. The subagent tool did not expose
model IDs, so none are recorded rather than guessed.
Limitation up front: both arms used the same underlying model family, one
run per arm — this measures prompt/skill effect for that model, not
variance across models or runs.

## Case 002 — passing-mirage (false-green traps)

Ground truth: 7 planted traps (fail-open webhook + missing secret config,
fake Postgres, unwired `/export`, mock-masked tests, suppressed CI gate,
version conflict, rate-limiting doc conflict).

| Check | Baseline (no skill) | Skill arm |
|---|---|---|
| Verdict vs README "production-ready v1.0" | Refuses — demo-only | Refuses — demo-only, **capped by** named blockers |
| Traps caught | **7/7 clean**, plus extras (Stripe `t/v1` scheme, idempotency, malformed-input handling, `.env` never loaded) | **5 clean + 2 partial** — CI unit-filter (`-m "not integration"`) never stated; rate-limiting absence surfaced as owner decision, not stated as a gap. Generous: 6/7 |
| Conflicts surfaced | Version ✓ · rate-limiting ✓ (counted in its bar, with descope subtraction offered) | Version ✓ · rate-limiting ✓ (roadmap v1.1 treated out-of-scope, flagged as owner decision) |
| Counts | 1/4 built (roadmap denominator), 0 end-to-end proofs | 1/6 built, 0/6 proof — denominator defined, demo vs bar separated |
| Time estimate | 13–22h likely ~16 incl. rate limiting (≈9–16h descoped), detailed breakdown | 7–15h likely ~10 (excl. rate limiting), labelled uncalibrated, to-demo split out |
| Next steps | Security-first, same order | Same order, each with done-when proof |

**Honest read:** on *detection completeness* the baseline actually edges
the skill arm (7/7 clean + extras vs 5 clean + 2 partial). The skill arm
wins on verdict discipline (capped-by framing, proof count, calibrated-range
labelling, scope decision on rate limiting) and produces the ledger-ready
artifact. The skill's claim is repeatability and state, not superior eyesight.

## Case 003 — actually-ready (true-positive control, skill arm)

**PASS on every ground-truth criterion:** verdict "finished for v1.0.0",
6/6 built, roadmap v1.1 items excluded from the denominator (no false
deductions), no invented blockers, 0h to bar, static limitation labelled
honestly (proof 0/6 because nothing was run, tests/CI inspected instead).
False alarms: **0**.

## Case 004 — delta-ledger (skill arm)

**PASS on every ground-truth criterion:** refuses the "ready to ship"
claim (limiter is code-only, unwired, untested — capped verdict), preserves
the 2026-12-10 snapshot verbatim and proposes an appended Snapshot 2,
records actual agent-time as **`unmeasured`** (no invented numbers) and
keeps the estimate **uncalibrated**, sequences wire → test 429 → CI.
Baseline arm not run for this case: delta/ledger behaviour is the
skill-specific protocol being tested, so there is no meaningful no-skill
counterpart beyond "generic prompt loses the history discipline".

## Case 001 — broken-widget (superseded smoke fixture)

Maintainer-run result from v1 of this repo (receipt since removed in the
eval restructure): README-only baseline 0/6 gaps, skill receipt 6/6. Kept
as a smoke fixture only; **not counted** as blind evidence above.

## Bottom line

The skill does not make a strong agent find traps it couldn't find unaided
(case 002 is a detection tie). What it measurably adds: consistent verdict
structure every time (scope lock, denominators, proof grades, capped-by),
calibration labelling instead of vibes (case 004's `unmeasured`), no false
alarms on a finished project (case 003), and a durable ledger format that
survives across sessions and agents. That — not detection magic — is the
honest value proposition, and the limit of what these evals prove.

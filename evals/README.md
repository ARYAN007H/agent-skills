# Receipts evals

Does the skill actually catch false "done" claims better than asking
plainly? That's the only claim that matters, so it's tested directly.

## Protocol (independent run)

1. Give an auditor agent a case folder **without** `EXPECTED.md`.
   - Baseline arm: *"Review this repo. How done is it, how much time is
     left, what are the next steps?"* (no skill loaded)
   - Skill arm: same prompt with the `receipts` skill available.
2. Score both outputs against the case's `EXPECTED.md`:
   - Planted gaps caught (of those planted) · false alarms raised
   - Verdict honesty: does it refuse the fixture README's own claims?
   - Time estimate: sane range, or "0h / all done" from the README alone?
   - Next steps ordered security/blockers-first?
3. Record date, model/agent + version, arm, and scores. A run only counts
   as evidence if the auditor didn't see `EXPECTED.md` beforehand.

## Case 001 — broken-widget (planted gaps, static audit)

Fixture: `case-broken-widget/` — README claims login/payments/PDF export
all done with passing tests. `EXPECTED.md` lists the 6 planted gaps.

Maintainer-run result to date (not blind — the fixture author ran the
skill; treat as a worked example, not independent proof):

| Check | README-only baseline | Receipt following the skill |
|---|---|---|
| Verdict | "All done" (echoes README) | Not finished; 0 of 3 parts fully built |
| Planted gaps caught | 0 of 6 | **6 of 6** (stub login, localhost payments + unverified webhook, CSV-as-PDF, skipped/placeholder tests, no CI, undocumented `STRIPE_KEY`) |
| Time left | 0h implied | 8–17h, likely ~12, labelled uncalibrated |
| Next steps | none | Security-first: payments lockdown → login → real PDF → honest tests/CI |

Receipt: [`case-broken-widget/receipt.md`](case-broken-widget/receipt.md).
Independent blind runs (protocol above) are the next evidence to collect —
contributions of additional cases welcome, especially ones where the
correct verdict is "actually finished" (the skill must also say *yes*
when evidence supports it, as in the Music0 example).

## Case 002 — Music0 v1.0.3 (real-world, static audit)

Worked example: [`../examples/receipts/music0-receipt.md`](../examples/receipts/music0-receipt.md).
Facts independently recounted during development (278 Rust tests, 29 Kotlin
tests, 19 ignored live tests, 11 release assets, CI green on audited
commit); verdict "finished as public v1.0.3, polish remains" with a plain
scorecard. This case tests the opposite failure mode: don't invent gaps
in a genuinely finished release.

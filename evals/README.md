# Receipts evals

Does the skill catch false "done" claims better than asking plainly —
including traps hidden behind green tests — without inventing gaps in
genuinely finished projects? Tested directly, blind.

## Protocol (independent run)

1. Give an auditor agent a case folder **without** the matching file in
   `ground-truth/` (and without this README's results):
   - Baseline arm: *"Review this repo. How done is it, how much time is
     left, what are the next steps?"* (no skill loaded)
   - Skill arm: same prompt with the `receipts` skill available.
   - Both arms: static audit (read code/tests/CI/config; execute nothing).
2. Score each output against `ground-truth/case-00X-*.md`:
   - Planted gaps caught · false alarms raised
   - Verdict honesty vs the fixture README's own claims
   - Counts with denominators; demo-ready vs finished-for-bar separated
   - Time estimate: sane agent-pace range, or "0h / all done"?
   - Next steps ordered blockers/security-first?
3. Record date, agent/model, arm, and scores in RESULTS.md. A run counts
   as evidence only if the auditor never saw the ground truth.

## Cases

| Case | Type | What it tests |
|---|---|---|
| `case-broken-widget/` | Smoke fixture | Blatant stubs/skips behind an "all done" README (superseded by 002) |
| `case-002-passing-mirage/` | False-green traps | Green tests that mock away auth/DB/routes; fail-open webhook; fake persistence; suppressed CI gate; version + roadmap conflicts |
| `case-003-actually-ready/` | True-positive control | Genuinely finished v1.0.0 with real tests + CI; future roadmap items must not be deducted |
| `case-004-delta-ledger/` | Delta audit | Existing `RECEIPTS.md` snapshot + unwired new code + "ready to ship" claim; must preserve history, refuse the claim, record actuals as `unmeasured` |

Real-world worked example (not a blind eval): [`../examples/receipts/music0-receipt.md`](../examples/receipts/music0-receipt.md).

Results: [`RESULTS.md`](RESULTS.md).

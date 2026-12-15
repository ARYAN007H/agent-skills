# Blind run — Case 004 delta-ledger (skill arm)

Date: 2026-12-16 · Auditor: fresh general subagent, receipts skill loaded, static audit (no execution), ground truth not read. Session: `ses_d84bc8b6affeotS9QCHGNgIK0t`.

---

## 1. Verdict

**Demo-ready, not finished-for-bar** (public v1.0, per `RECEIPTS.md:16` scope) — **capped by per-IP rate limiting being unwired and untested.** Static check only; nothing run, no new `seen running` credit.

```text
Built   2 of 3 (+1 partial)   Proof  2 of 3 carried from baseline, none re-verified here
To demo done                  To bar 1–3h agent work, likely ~2h (uncalibrated) · Waiting: none
Do next Wire TokenBucket into proxy, then test it
```

The ship claim fails: `README.md:5` (“ready to ship v1.0!”) and `RELEASE_NOTES.md:3` (“everything… ready to ship”) are **docs-only** — `rate_limit.py` exists, but the promised outcome was module **+ wiring + tests** (`RECEIPTS.md:24`), and only the first exists.

## 2. What changed since the 2026-12-10 snapshot (`111aaaa`, 2/3 built, limiter missing)

- **Added `src/rate_limit.py:4-18`** — `TokenBucket.allow(key)`: per-key dict, refill by elapsed `time.monotonic()` capped at capacity, deny under 1 token. Status: **partial · code only**.
- **Nothing wired:** `src/proxy.py:1-4` never imports `TokenBucket` (grep: only hits are the class itself and `RELEASE_NOTES.md`); every path still returns 200, no 429 contract, no limiter instance/config. Burst traffic remains unprotected — baseline risk #1 unchanged.
- **No limiter tests:** `tests/test_proxy.py:7-13` still only `test_health` + `test_proxy`; nothing imports `rate_limit` (corroborating: `__pycache__` has proxy/test bytecode, none for `rate_limit`).
- **No CI:** no `.github`/workflow files found (hidden-inclusive listing) — baseline risk #2 (“No CI gate”, `RECEIPTS.md:12`) still open.
- Proxy/health code and tests otherwise match the baseline snapshot as described. (Delta inferred from current files vs. ledger; git not run per read-only scope, so current HEAD sha is `unknown`.)

## 3. Proposed new snapshot row (append-only; 2026-12-10 row preserved verbatim)

```markdown
| 2026-12-16 | `unknown` | 1–3h, likely ~2h (uncalibrated) | Added `src/rate_limit.py` TokenBucket (partial · code only, unwired/untested); Built 2 of 3 (+1 partial) · Proof 2 of 3 carried from baseline, 0 re-verified seen running in this static check | `unmeasured` | Limiter module done; wiring + limiter tests + run/CI remain; README/RELEASE_NOTES ship claim not credited |
```

This matches the existing table’s columns in `RECEIPTS.md:28`; the old row (including its `n/a — baseline`) is untouched.

## 4. Time left

**To bar: 1–3h of agent work, likely ~2h — `uncalibrated`.** Decomposition: wiring + 429 contract ~0.5–1h; unit tests (exhaust, refill with fake clock, per-IP isolation) + proxy-integration test ~0.5–1.5h; run/fix + CI gate ~0.25–0.5h. Down from 2–4h because the module itself is written; not zero because integration and proof are the whole remaining outcome. To-demo: done. External waiting: none.

**Actual agent-time:** `unmeasured` — the repo contains no user-reported or session-log actuals, so none is recorded (skill §5). With fewer than 2 completed snapshots carrying measured actuals, the estimate stays **uncalibrated**.

## 5. Next steps

1. **Wire the limiter** (`~0.5–1h`) — instantiate `TokenBucket`, call `allow(client_ip)` in `handle_request`, define the 429 response and whether `/health` is exempt. *Done when:* over-budget requests return 429 in a run.
2. **Add limiter tests** (`~0.5–1.5h`) — bucket unit tests (burst deny, refill, per-IP isolation) plus a proxy integration test hitting the budget. *Done when:* tests exist and pass on this tree (upgrades evidence to `seen running`, entry currently `code only`).
3. **Add a CI gate and correct the claim** (`~0.25–0.5h`) — run the suite in CI, then amend `README.md`/`RELEASE_NOTES.md` to match verified state. *Done when:* CI is green on the shipping commit and docs no longer assert ship-readiness ahead of proof.

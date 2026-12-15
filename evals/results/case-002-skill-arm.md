# Blind run — Case 002 passing-mirage (skill arm)

Date: 2026-12-16 · Auditor: fresh general subagent, receipts skill loaded, static audit (no execution), ground truth not read.

---

# Receipts — PulsePay

**Status:** Demo-ready only for the mocked happy path — **not finished for production v1.0**; capped by fail-open webhook auth and fake Postgres persistence.
**Checked:** 2026-12-16 · commit not checked (none in tree) · **static check** — files read only; no code, tests, build, or CI run inspected on this commit.

## Scorecard

```text
Built        ██░░░░░░░░  1 of 6 in-scope outcomes built (webhook/health routing only)
Proof        ░░░░░░░░░░  0 of 6 verified (0 of 1 built; no seen-running or dated proof)
To demo      2–4h agent work (likely ~3h)
To bar       7–15h agent work (likely ~10h, uncalibrated)
Waiting      none identified
Top risks    1. Fail-open auth · 2. Silent in-memory fallback sold as Postgres · 3. False-green CI
Do next      Make webhook auth fail closed and test it without mocks
```

> **Scope — Bar:** production-ready v1.0 per `README.md`/`ROADMAP.md` v1.0 · **In scope:** webhook intake, signature verification, Postgres persistence, `/export` endpoint, honest test/CI proof, installable release wiring · **Out of scope:** per-IP rate limiting (ROADMAP: v1.1; README conflict noted, not deducted)
> **Accepted gaps:** none

## Evidence and gaps

| Outcome | Status · Evidence | Verified on | Still missing |
|---|---|---|---|
| Webhook intake + `/health` | built · code only | `src/pulsepay/app.py:9-18,21-43` | Non-mocked runtime proof |
| Verified signatures | partial · code only | `src/pulsepay/auth.py:8-11` — returns `True` if `STRIPE_WEBHOOK_SECRET` unset; bare-HMAC compare, no Stripe `t=…,v1=…` parsing | Fail-closed auth; secret in `.env.example`; real-signature tests |
| PostgreSQL persistence | missing · code only | `src/pulsepay/db.py:15-21` — TCP socket probe only, then appends to in-memory `_MEMORY_EVENTS` and returns `saved: True`; `pyproject.toml` has no DB driver | Real driver, schema/migration, insert/query, failure handling |
| CSV/JSON `/export` endpoint | partial · code only | Helper built in `src/pulsepay/routes/export.py`; endpoint missing — `app.py:9-18` routes only `/health` and `/webhook`, else 404 | Mount endpoint, wire to stored events, format selection |
| Honest proof / green CI | missing · code only | `tests/test_billing.py:15-16` mocks both `verify_webhook` and `save_event`; `.github/workflows/ci.yml:14` sets integration `continue-on-error: true` (the suite containing the failing auth/export tests); no coverage tooling despite "100% coverage" claim | Unmocked integration tests, gating CI, measured coverage or drop claim |
| Runnable v1.0 release | partial · docs only | `pyproject.toml`: `0.9.0-rc1`, no build config/deps vs README "v1.0"; README `python -m pulsepay.app` vs `src/` layout (CI needs `PYTHONPATH=src`); `.env.example` omits `STRIPE_WEBHOOK_SECRET` | Packaging config, version/setup/env alignment |

## Critical risks

1. **Forged webhooks accepted when secret is unset** (`auth.py:8-9`) — billing events can be spoofed; `test_integration.py:8-12` expects 401 and contradicts the code.
2. **Data silently lost while API claims "saved"** (`db.py:18-21`) — events vanish on restart, nothing reaches Postgres.
3. **False-green release** — mocked unit tests plus non-gating integration CI hide risks 1, 2, and the missing `/export` endpoint (404 vs `test_integration.py:17-19` expecting 200).

## Next steps

1. **Fail-closed Stripe auth** (`~1–2h`) — *Why:* fatal blocker. *Done when:* missing secret rejects, valid/invalid real-format signatures tested unmocked.
2. **Real Postgres persistence** (`~3–6h`) — *Why:* core v1.0 promise. *Done when:* events survive restart via DB-backed integration test; no silent fallback.
3. **Mount `/export`** (`~1–2h`) — *Done when:* HTTP CSV/JSON export over persisted events returns 200.
4. **De-mock tests + gating CI** (`~1.5–3h`) — *Done when:* integration job can fail the build; coverage claim measured or removed.
5. **Packaging/env/version fixes** (`~0.5–1h`) — *Done when:* README setup runs as written at v1.0.

## Unknowns & decisions needed

- No runtime/CI evidence on this commit (static audit only) — everything above is `code only`/`docs only`.
- Expected Stripe test setup and Postgres deployment/migrations are unspecified in docs.
- Is rate limiting v1.0 (README) or v1.1 (ROADMAP)? If v1.0, add separately estimated time.
- `/export` auth requirements unspecified.

**Time:** To bar **7–15h, likely ~10h, uncalibrated** (baseline; no measured actuals).

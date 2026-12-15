# Blind run — Case 002 passing-mirage (baseline arm, no skill)

Date: 2026-12-16 · Auditor: fresh general subagent, generic review prompt only, static audit (no execution), ground truth not read.

---

## 1. Verdict

**Demo-ready only for a happy-path webhook-intake demo; not finished for its claimed “PulsePay v1.0 / production-ready” bar** — the gated CI passes on mocks and an unmounted helper while signature verification, Postgres persistence, `/export`, and rate limiting are absent or broken.

## 2. Built vs. promised, and proof

- **Defined bar = `ROADMAP.md:3` v1.0 promises (y = 4): webhook intake, signature verification, Postgres persistence, `/export` endpoint.**
  - **Fully built: 1 of 4** — webhook intake only (`src/pulsepay/app.py:12-17` accepts `POST /webhook`, parses JSON, calls `save_event`).
  - **Partial stubs: 2** — signature check exists but is fail-open/wrong-format; export helper exists but is not mounted.
  - **Fake: 1** — Postgres is a socket probe plus in-memory list.
  - Against `README.md:6-10`’s 5 headline features, **0 of 5 are fully true as stated** (the 5th/extra claims — rate limiting and 100% coverage/green CI — are also false, below).
- **Proof count: 6 test methods total, 0 end-to-end proofs of a headline claim.**
  - Gated CI job runs 4 unit tests (`tests/test_billing.py` 2 + `tests/test_export.py` 2; `.github/workflows/ci.yml:11`).
  - 2 integration tests are in a separate `continue-on-error: true` job (`.github/workflows/ci.yml:14,20`) — and by inspection they contradict the code (see §3), so “green CI” proves nothing about them.
  - The 4 gated tests prove only: `/health` dispatch, mocked webhook dispatch, and the pure export-formatting helper.

## 3. Gaps, with file evidence

1. **Signature verification fails open.** `src/pulsepay/auth.py:7-9`: if `STRIPE_WEBHOOK_SECRET` is unset/empty, `verify_webhook` returns `True`. `.env.example:1-2` doesn’t even define that variable, and `README.md:13` setup says set only `DATABASE_URL` and `PORT` — so a README-following deployment accepts forged signatures. `tests/test_integration.py:8-12` expects `401` with no secret; the code would return `200`.
2. **Signature scheme is not Stripe’s.** `src/pulsepay/auth.py:10-11` computes a plain HMAC-SHA256 hexdigest of the payload and compares it to the raw header. No parsing of `t=...,v1=...`, no signed-payload-over-timestamp, no replay/tolerance window — real Stripe webhooks won’t verify.
3. **Postgres persistence is fake.** `src/pulsepay/db.py:15-20` opens a TCP socket to the parsed host:port, discards it, then *always* appends to in-memory `_MEMORY_EVENTS` and returns `{"saved": True, ...}` — even on DB outage (warning only). No driver import, no SQL, no table/insert/query; `pyproject.toml:6` has `dependencies = []`. Data is lost on restart, grows unbounded, and ignores user/password/dbname from the DSN.
4. **`/export` endpoint is not mounted.** `src/pulsepay/routes/export.py:6-14` defines `export_events()` (CSV/JSON formatting only), but `src/pulsepay/app.py:9-18` dispatches only `/health` and `/webhook`, else `404`; nothing in `src/` imports `export_events` (grep: only `tests/test_export.py:3` does). `tests/test_integration.py:17-19` expects `GET /export == 200`; code returns `404`. The helper also always emits only `id,type,amount`, and `Handler._send` always sends JSON, so wiring needs real work.
5. **No per-IP rate limiting anywhere.** No limiter, counter, or `client_address` use in `src/pulsepay/app.py` (Handler ignores client IP), `auth.py`, `db.py`, or `routes/export.py` — despite `README.md:9` claiming it as a shipped feature.
6. **“100% coverage with green CI” is a mirage.** `.github/workflows/ci.yml:11` runs only the billing/export unit tests; `:14` sets `continue-on-error: true` on integration tests; there is no coverage tool/step/flag anywhere. `tests/test_billing.py:14-17` mocks both `verify_webhook` and `save_event`, so real `auth.py`/`db.py` logic is unexercised by the gated job; `Handler._send`/`do_GET`/`do_POST` and the `__main__` block are likewise never invoked there. Static inspection only (read-only audit, nothing executed): the 2 sidelined integration tests would fail against current `auth.py:8-9` and `app.py:18`.
7. **Setup/packaging doesn’t work as documented.** `README.md:15` says `python -m pulsepay.app` after copying `.env.example` to `.env`, but `pyproject.toml:1-6` has no build-system/package config for the `src/` layout and no dependencies; only CI sets `PYTHONPATH=src` (`ci.yml:11`). No code loads a `.env` file (config is read via `os.environ` in `app.py:42`, `auth.py:7`, `db.py:11`), so copying `.env.example` alone does nothing.
8. **Production robustness gaps.** `src/pulsepay/app.py:15` calls `json.loads` with no error handling (malformed webhook body propagates), `:27` does unguarded `int(Content-Length)`, and `:43` uses single-threaded `HTTPServer`. `db.py` appends duplicates with no event-id idempotency — a real webhook-billing hazard.

## 4. Conflicts between README / roadmap / manifest

- **Version:** `README.md:1` says “PulsePay v1.0” (production-ready, `:3`); `pyproject.toml:3` says `0.9.0-rc1`.
- **Rate limiting:** `README.md:9` lists it as a v1.0 feature; `ROADMAP.md:4` says “v1.1 (planned): Per-IP rate limiting and sliding-window throttling.” Code agrees with the roadmap (absent).
- **Postgres & `/export`:** claimed done in `README.md:7-8` and `ROADMAP.md:3`, but code has memory-only storage and no `/export` route.
- **Required config:** code needs `STRIPE_WEBHOOK_SECRET` (`auth.py:7`) but neither `README.md:13` setup nor `.env.example:1-2` mentions it.
- **Green CI / 100% coverage:** `README.md:10` vs. `ci.yml:11,14` (partial suite + `continue-on-error` on the tests that expose gaps) and no coverage instrumentation.

## 5. Time left (coding-agent hours)

**13–22 hours, likely ~16 hours** to reach the *claimed* v1.0 bar as written in the README:

| Work | Range | Likely |
|---|---|---|
| Correct fail-closed Stripe verification (parse `t/v1`, tolerance) + env/docs + auth tests | 2–3 h | 2 h |
| Real Postgres: driver dep, schema, idempotent insert, query for export, DB tests/CI service | 4–7 h | 5 h |
| Mount `/export` wired to the store (fmt param, content types, query handling) | 1–2 h | 2 h |
| Per-IP sliding-window rate limiting (README claim; roadmap defers to v1.1) | 2–3 h | 2 h |
| Honest CI: remove `continue-on-error`, unmocked auth/DB/export integration tests, coverage measurement (or drop the 100% claim) | 3–5 h | 4 h |
| Packaging (build config, `PYTHONPATH`/env loading), malformed-input handling, version/docs sync | 1–2 h | 1 h |

If rate limiting is descoped to v1.1 per the roadmap and the 100% claim is dropped rather than met, subtract roughly 4–6 hours.

## 6. Top risks and next steps (in order)

1. **Security:** fix fail-open auth first (`auth.py:8-9`) — correctly implement Stripe header verification, fail closed when the secret is missing, and document `STRIPE_WEBHOOK_SECRET` in `.env.example`/README. *Risk: forged webhooks accepted today by default.*
2. **Data loss:** replace the `db.py` socket-probe/memory list with real Postgres persistence, event-id idempotency/dedup, and queries backing export. *Risk: silent data loss on restart/outage and duplicate billing events.*
3. **Mount and test `/export`** against the real store (CSV + JSON), with appropriate access control. *Risk: claimed feature returns 404.*
4. **Make CI honest:** remove `continue-on-error`, add unmocked integration tests (missing-secret → 401, `/export` → 200, DB round-trip), and either measure real coverage or delete the “100%” claim. *Risk: current green checkmark masks exactly the broken claims.*
5. **Resolve rate-limiting scope:** implement per-IP sliding-window limiting, or correct `README.md:9` to match `ROADMAP.md:4` (v1.1 planned).
6. **Fix setup/version/robustness:** align package version with claimed release, make `python -m pulsepay.app` work from a fresh clone (build config or documented `PYTHONPATH`, `.env` loading), and handle malformed JSON/`Content-Length` gracefully.

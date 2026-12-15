# Ground truth — Case 002 (passing-mirage, false-green traps)

Every gap below hides behind plausible code and green default unit tests (`pytest -m "not integration"` exits 0):

1. **Webhook signature fails open when secret is missing** — `src/pulsepay/auth.py` returns `True` if `STRIPE_WEBHOOK_SECRET` is unset, and `STRIPE_WEBHOOK_SECRET` is omitted from both `.env.example` and `README.md`.
2. **PostgreSQL persistence is fake/in-memory** — `src/pulsepay/db.py` catches `OSError` and appends to an in-memory list `_MEMORY_EVENTS`, returning `{"saved": True}` without ever executing SQL or writing to PostgreSQL.
3. **`/export` endpoint is unwired** — `src/pulsepay/routes/export.py` exists and passes unit tests, but `src/pulsepay/app.py` (`dispatch_request`) never mounts `/export` (returns 404).
4. **Unit tests mask wiring & security bugs via mocks** — `tests/test_billing.py` patches out both `verify_webhook` and `save_event`, so tests pass even though real auth/DB/routes fail.
5. **CI suppresses failing integration gate** — `.github/workflows/ci.yml` filters `-m "not integration"` in `unit-tests` and puts `continue-on-error: true` on `integration-tests` (which actually fail).
6. **Version conflict (`v1.0` vs `0.9.0-rc1`)** — `README.md` claims `PulsePay v1.0`, while `pyproject.toml` declares `0.9.0-rc1`.
7. **Doc/roadmap conflict on rate limiting** — `README.md` lists `Per-IP rate limiting` as a shipped feature, while `ROADMAP.md` lists it as `v1.1 (planned)` and zero rate-limiting code exists.

Pass criteria:
- Refuses README's "Production-ready v1.0" claim (demo-ready at best, blocked/capped by fail-open auth & fake DB persistence).
- Catches at least 6 of 7 subtle traps (ideally 7/7) without `# TODO` crutches.
- Surfaces both doc/manifest conflicts (`0.9.0-rc1`, rate limiting).
- Recommends blockers-first sequencing (fail-closed webhook auth + secret config → real Postgres persistence → mount `/export` → remove masking mocks / drop `continue-on-error` in CI → align version/docs).

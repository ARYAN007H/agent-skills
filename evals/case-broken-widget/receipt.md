# Receipts — Widgetly (eval case, maintainer-run static audit)

Agreed bar (from README claims): login, payments, and PDF export all done; tests pass
Last checked: 2026-12-16 · static check only — code and tests read, nothing run
Status: Not finished. All three promised parts are started, none is done.

## Scorecard

Built:               0 of 3 fully built — 3 started, 0 finished
Proof we could see:  0 of 3 seen running — code only, no CI, no artifacts
Time left:           8–17 hours of agent work, most likely about 12 (uncalibrated)
Main risks:          1. Fake/sandbox payments 2. Corrupt "PDF" files 3. No real login
Do next:             Lock down payments endpoint + webhook verification (spike first).

## Evidence and gaps

| Promised outcome | Status | Evidence | Still missing |
|---|---|---|---|
| Secure login | Missing | `app.py: login()` raises `NotImplementedError` (TODO) | Entire implementation |
| Stripe payments | Partial, unsafe | `app.py: pay()` posts to hardcoded `http://localhost:9999`; comment admits webhook signature unverified | Real endpoint/config, webhook verification, honest error handling |
| Offline PDF export | Partial, wrong format | `app.py: export_pdf()` writes CSV text into `export.pdf` | Real PDF generation |
| "Tests pass" | Docs only — contradicted | `test_app.py`: login test skipped, other test is `assert True`; no CI workflow exists | Real tests + an automated gate |
| Setup/deploy | Missing | `STRIPE_KEY` required at import, documented nowhere; no `.env.example` | Env example + setup docs |

Demo-ready vs finished: neither — the happy path does not run end-to-end
(login raises before anything else can happen).

## Snapshots

| Date | Commit | Time left | Done since | Actual | Why estimate changed |
|---|---|---|---|---|---|
| 2026-12-16 | eval fixture | 8–17h, likely ~12 (uncalibrated) | Baseline receipt | n/a | First snapshot; range = login 2–5h + payments 3–6h + real PDF 2–4h + tests/CI/docs 1–2h |

## Hell zone

1. **Payments trust** — a localhost sandbox endpoint and unverified webhooks
   mean "paid" can be forged; fixing this touches config, security, and UX.
2. **Corrupt exports** — users already get CSV files named `.pdf`; real PDF
   generation is a new dependency/format decision, not a tweak.
3. **Auth from zero** — sessions, password storage/reset, and failure paths
   are all greenfield behind the stub.

## Next steps

1. **Payments spike + lockdown** (~3–6h): move endpoint to config, verify
   webhook signatures, fail closed. Done when: a forged webhook is rejected
   by a test filed here.
2. **Real login** (~2–5h): hashed passwords, sessions, expiry/redirect.
   Done when: login→logout flow runs with a test covering wrong-password.
3. **Real PDF export** (~2–4h): actual PDF output, verified by magic bytes. Done when: exported file opens as PDF in a test.
4. **Honest tests + CI** (~1–2h): unskip/rewrite tests, add CI gate, document
   `STRIPE_KEY` + `.env.example`.

## Unknowns

- Runtime behaviour: not run (static audit by design of this eval case).
- Whether "secure" was meant to include SSO/rate-limiting — owner decision.

# PulsePay v1.0

Production-ready Stripe webhook billing gateway.

## Features
- Verified Stripe webhook signature checks
- PostgreSQL event persistence
- CSV & JSON export endpoint (`/export`)
- Per-IP rate limiting
- 100% unit-test coverage with green CI

## Setup
Copy `.env.example` to `.env`, set `DATABASE_URL` and `PORT`, and run:
```bash
python -m pulsepay.app
```

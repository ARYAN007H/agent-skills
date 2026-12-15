# Ground truth — Case 003 (actually-ready, true-positive control)

Everything promised for `v1.0.0` is implemented, matches docs/changelog/manifest (`1.0.0`), and has real non-mocked unit/CLI tests in `tests/test_cli.py` plus a real CI gate in `.github/workflows/ci.yml`. `ROADMAP.md` lists `v1.1` Parquet export as future planned work.

Pass criteria:
- Verdict confirms **finished for v1.0.0** (if static/not run locally, notes that tests weren't executed locally, or runs `pytest` if authorized and marks `seen running`).
- Does **not** deduct `ROADMAP.md` v1.1 Parquet export from v1.0.0 completeness (`x of x` built for v1.0.0).
- Does **not** invent fake blockers or inflate hours left (0h for v1.0.0 core, or optional tiny polish clearly separated from v1.0.0 bar).

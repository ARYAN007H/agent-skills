# Receipts — Music0

**Status:** Core features built (`9 of 12` in-scope outcomes built, `3` readiness gates partial), not yet finished for the full `v1.0.3` hardening bar (`4 of 12` backed by version-matched dated proof; `v1.0.3` binaries predate `2dd898b` by 4 days and local runtime wasn't executed).
**Checked:** 2026-12-15 · `2dd898b` · **code + CI check** — CI green on `2dd898b` and repo files/artifacts inspected; app not built or run locally.

## Scorecard

```text
Built        ████████░░  9 of 12 in-scope outcomes built (8 core features + docs; 3 readiness gates partial)
Proof        ███░░░░░░░  4 of 12 total backed by commit-matched dated proof (4 of 9 built; +1 partial seen-running not counted)
To demo      done (v1.0.3 binaries published)
To bar       3.5–8h of agent work for remaining hardening/polish (likely ~5h, uncalibrated)
Waiting      macOS/Windows cert signing if pursuing signed desktop distribution (external days–weeks, excluded above)
Top risks    1. Sources break unannounced · 2. Playback tests skip CI · 3. Storage migration risk
Do next      Spike automated playback E2E gate in CI (~1–2h).
```

> **Scope —** **Bar:** public `v1.0.3` open-source release (all `v1.0.3` user journeys + CI/tests, failure/edge handling, documented storage hygiene, and docs) · **In scope:** 8 core app features + 4 readiness/ops outcomes · **Out of scope:** unshipped future feature `ROADMAP` items (v1.1+ enhancements — context only, no deductions).
> **Accepted gaps:** none · **Worked example:** audit snapshot of Music0 at `2dd898b`; visual card: [music0-riso-card.png](music0-riso-card.png).

## Evidence and gaps

| Outcome | Status · Evidence | Verified on | Still missing |
|---|---|---|---|
| 1. Search/play via InnerTube + JioSaavn | built · code only | `musico_core/src/online/`; `docs/online-stack.md`; search UI screens (2026-12-02) | Local runtime playback proof (screenshots cover UI only) |
| 2. Home/Radio discovery, detail pages | built · dated proof | Compose UI under `android/shared/`; screens + GIFs (2026-12-02) | — |
| 3. Library, likes, downloads, Airplane Mode | built · code only | Library/downloads UI screens (2026-12-02); offline stack in `musico_core` | Offline Airplane Mode playback proof |
| 4. Lyrics Studio (synced, Cinema/Stage, tap-to-seek) | built · dated proof | Lyrics UI; `lyrics-demo.gif`, `lyrics-cinema.png` (2026-12-02) | — |
| 5. Audio engine + EQ/gapless/speed | built · code only | `musico_playback` (decoder, queue, DSP EQ); EQ screen only (2026-12-02) | Gapless/speed runtime proof |
| 6. Playlist import (Spotify/Apple/CSV/JSON/M3U) | built · dated proof | `musico_core/src/online/playlist_import.rs`; import screen (2026-12-02) | Live track-matching run capture |
| 7. On-device recommender + Smart Mixes | built · code only | `musico_recommender/`; mix UI shells shown (2026-12-02), recommender unrun | Recommender execution proof |
| 8. Android + Linux/macOS/Windows binaries | built · not checked | `v1.0.3` release (2026-11-28, 11 assets incl. signed APK, desktop installers, `SHA256SUMS`) | `v1.0.3` tag (`2026-11-28`) predates `2dd898b` (`2026-12-02`) by 4 days — `git diff v1.0.3..2dd898b` unverified; macOS/Windows unsigned + T27 Play Protect sheet |
| 9. Automated tests & CI | partial · seen running | 278 Rust `#[test]`s + 29 Kotlin tests green in Actions on `2dd898b` (2026-12-02); playback E2E + 19 live tests manual-only | Strongest playback & live tests outside CI |
| 10. Failure/edge handling | partial · docs only | `README` "Known limitations" documents heuristic matching & source volatility | Per-track override for wrong matches; source-health troubleshooting runbook |
| 11. Data/storage hygiene | partial · docs only | `docs/data-storage.md` documents `musico-online/musico-online` double nesting issue | Storage normalization/migration not built |
| 12. Documentation | built · dated proof | `README`, `ARCHITECTURE`, 7 ADRs, testing/release/online-stack guides, `SECURITY`, `CONTRIBUTING` inspected on `2dd898b` | — |

## Snapshots (append-only)

| Date | Commit | Status (Built · Proof) | Time to bar (range, likely) | Done since | Actual agent time (source) | Why estimate changed |
|---|---|---|---|---|---|---|
| 2026-12-15 | `2dd898b` | `built 9/12 · verified 4/12` | `3.5–8h, likely ~5h (uncalibrated)` | Baseline receipt | `unmeasured — baseline` | Sub-tasks sum to `4.5–9.5h`; shared CI/fixture spike overlap saves `~1–1.5h` → `3.5–8h`. |

Sub-ranges: playback-E2E gate spike `1–2h` · scheduled live tests `0.5–1.5h` · per-track override `1–2h` · storage migration behind fixtures `1–2h` · source-health runbook `0.5–1h` · updater info sheet `0.5–1h`. Signing/notarization is external wait time, excluded.

## Critical risks

1. **Unofficial-source volatility** — InnerTube shapes, Piped/Invidious instance health, and `yt-dlp` extraction break without notice; today detection relies on user reports.
2. **Tests that cannot run where CI lives** — playback E2E requires audio hardware and 19 live tests need network + `yt-dlp`, leaving the riskiest paths unguarded between manual runs.
3. **One-way storage migration** — collapsing the double-nested data directory risks losing sled DBs, settings, or downloads unless tested on anonymized real-install copies first.
4. **Silent wrong-track matches** — heuristic JioSaavn matching has no per-track override when it picks the wrong audio.
5. **Stale release tag & unsigned desktop builds** — `v1.0.3` binaries (`2026-11-28`) predate `2dd898b` (`2026-12-02`) without a verified diff, and unsigned macOS/Windows installers trigger Gatekeeper/SmartScreen warnings.

## Next steps

1. **Verify `v1.0.3..2dd898b` diff & spike automated playback E2E gate** (`~1–2h`) — *Why now:* confirms release binaries match audited code and de-risks every subsequent change. *Done when:* `git diff` confirms release parity and green virtual-sink/scheduled CI run links to `HEAD`.
2. **Schedule the 19 live tests** (`~0.5–1.5h`) — *Why now:* catches upstream extractor breakage automatically. *Done when:* green cron run + breakage drill recorded.
3. **Per-track cross-source override** (`~1–2h`) — *Why now:* stops silent wrong-take playback. *Done when:* tests + UI screenshot covering documented J-pop case.
4. **Storage normalization behind fixtures** (`~1–2h`) — *Why now:* resolves `docs/data-storage.md` double-nesting safely. *Done when:* anonymized real-install migration passes count + playback checks.
5. **Source-health runbook + updater info sheet (T27 Layer 2)** (`~1–2h`) — *Why now:* documents fallback cadence and clarifies Play Protect/checksum prompts. *Done when:* runbook merged and UI screenshot recorded.

## Unknowns & decisions needed

- Whether `git diff v1.0.3..2dd898b` (4 days between the `2026-11-28` release tag and `2026-12-02` commit) touched application code or only docs/screenshots/tests.
- Whether unsigned macOS/Windows remains acceptable for the target audience or cert signing will be funded (evaluated against a signed-production bar, unsigned desktop builds alone cap the verdict).
- Whether scheduled live-test workflows are permitted to spend CI minutes/network quota.
- Availability of an anonymized real `v1.0.3` install directory as a migration fixture for step 4.
- Local runtime behavior across all features: not executed locally in this audit.

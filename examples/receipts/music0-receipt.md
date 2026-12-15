# Receipts — Music0

Agreed bar: **public v1.0.3 open-source release** (the promises in README/CHANGELOG for this version; post-v1.0.3 ROADMAP items are out of scope, not deductions)
Last checked: 2026-12-15 · commit `2dd898b` · **static audit — the app was not built or run** (code, screenshots, CI history, and release files only)
Status: Finished as a public v1.0.3 release; what remains is proof/operations polish, not missing features.

## Scorecard

```text
Built              8 of 8 promised core parts are built
Proof we could see 7 of 8 core parts also have a screenshot or release file
                   (recommender: code only — not seen running)
Time left          3–10 hours of agent work, most likely about 6
                   Signing Mac/Windows builds is waiting time outside
                   that total (certificates, not work hours).
Main risks         1. YouTube/JioSaavn sources can break without warning
                   2. Strongest tests can't run in CI yet
                   3. Moving user data safely (storage layout)
Do next            Put playback tests into an automatic check (spike first).
```

Text twin: Music0 v1.0.3 is finished as a public release. All eight core
parts the README promises for this version are built, and seven of the
eight also have a dated screenshot, GIF, or published release file behind
them; the recommender is code-only. Closing the remaining proof and
operations gaps is roughly 3–10 hours of agent work, most likely about 6.
Signing the macOS/Windows builds would add outside waiting time, not agent
hours. This was a static audit — the app was not run — so runtime
behaviour is inferred from code, screenshots, CI, and release artifacts.

## Evidence and gaps

Outcome = one inventoried v1.0.3 promise (12 total). Status words are plain:
*dated proof* = artifact of that surface that week; *code only* = implemented,
not seen running; *partial* = works with a known gap; *strong* = inspected docs.

| # | Promised outcome | Status | Evidence | Still missing |
|---|---|---|---|---|
| 1 | Search/play via InnerTube + JioSaavn, tiered resolution, loopback streaming | Dated proof (screens) | `musico_core/src/online/`; docs/online-stack.md; search/albums screenshots | Playback itself not captured/run (static audit) |
| 2 | Home/Radio discovery, detail pages | Dated proof | Compose screens under `android/shared/.../ui/`; screenshots + GIFs refreshed 2026-12-02 | — |
| 3 | Library, likes, playlists, downloads, LRU cache, Airplane Mode | Dated proof (screens); Airplane playback code-only | Library/downloads/settings screens; download stack in `musico_core` | Offline playback behaviour not artifact-proven |
| 4 | Lyrics Studio (synced, Cinema/Stage, tap-to-seek) | Dated proof | Lyrics UI; lyrics-demo.gif, lyrics-cinema.png | — |
| 5 | Audio engine + EQ/gapless/speed | Dated proof (EQ screen); engine behaviour code-only | `musico_playback` (decoder, queue, DSP EQ); equalizer screenshot | Gapless/speed behaviour not artifact-proven |
| 6 | Playlist import (Spotify/Apple/CSV/JSON/M3U) | Dated proof (import screen) | `musico_core/src/online/playlist_import.rs`; import-playlist screenshot | Live matching progress not captured |
| 7 | On-device recommender + Smart Mixes | Code only | `musico_recommender/`; screenshots show mix surfaces, not a recommender run | Execution not artifact-proven |
| 8 | Android + Linux/macOS/Windows apps | Dated proof (release) | CMP sources; **v1.0.3 release 2026-11-28, 11 assets** incl. signed APK, .deb/.rpm/.AppImage/.flatpak/.dmg/.msi + SHA256SUMS | macOS/Windows **unsigned** (documented Gatekeeper/SmartScreen friction) |
| 9 | Automated proof | Partial | 278 Rust `#[test]`s + 29 Kotlin tests; CI green on audited commit (Actions run 2026-12-02, `2dd898b`). Playback E2E needs a real audio device and is CI-excluded; 19 live-network tests are `#[ignore]` (manual only) | Strongest runtime tests are in no automated gate |
| 10 | Failure/edge behaviour | Partial | README “Known limitations” (heuristic cross-source matching, volatile unofficial sources, source-bounded quality) | No per-track override for wrong matches; breakage response is manual |
| 11 | Data/storage hygiene | Partial | docs/data-storage.md; ROADMAP §3 names `musico-online/musico-online` double nesting | Normalisation/migration not done (data-loss risk if rushed) |
| 12 | Documentation | Strong | README, ARCHITECTURE, 7 ADRs, testing/release/online-stack deep dives, SECURITY, CONTRIBUTING | In-app Play Protect explanation sheet (ROADMAP T27 Layer 2) not built |

**Demo-ready vs finished-for-the-bar:** demo-ready and core-finished are the
same here — the app *is* the v1.0.3 release. The remaining gap is between
“released” and “rock-solid”, not between demo and product. Judged against a
*signed production* bar instead, the verdict would be “not finished” —
capped by unsigned macOS/Windows builds.

## Snapshots (estimate history / calibration)

| Date | Commit | Time left (range, likely) | Done since | Actual agent time | Why the estimate changed |
|---|---|---|---|---|---|
| 2026-12-15 | `2dd898b` | 3–10h, likely ~6 (uncalibrated) | Baseline receipt (static audit) | n/a — baseline | First snapshot. No timing history yet; ranges come from decomposing rows 9–12 + signing exclusion, not a size table. |

Recording actuals against this baseline is how the next snapshot becomes
calibrated: when a step below finishes, log estimated vs actual agent-hours
here instead of editing the old row.

Per-step sub-ranges (overlap — shared spikes/fixtures — so the total is not
a plain sum): playback-E2E gate spike ~0.5–2h · scheduled live tests
~0.5–1.5h · per-track override ~1–2h · storage migration behind fixtures
~1–2h · source-health runbook ~0.5–1h · updater info sheet ~0.3–0.8h.
Signing/notarization, if pursued, is external elapsed time (days–weeks of
waiting), excluded from agent-hours above.

## Hell zone

1. **Unofficial-source volatility** — InnerTube shapes, Piped/Invidious
   instance health, and `yt-dlp` extraction all break without notice.
   Impact: playback itself. Uncertainty: high, recurring. Today detection
   is “a user reports it”.
2. **Tests that can't run where CI lives** — playback E2E needs audio
   hardware; live tests need network + `yt-dlp` (240s budgets). The
   riskiest code paths regress silently between manual runs.
3. **Storage migration** — collapsing the double-nested data dir without
   losing any user's sled DB, settings, or cached downloads. One-way door;
   needs fixture copies of real installs before touching code.
4. **Wrong-take persists silently** — heuristic JioSaavn matching has no
   per-track override, so a bad match plays the wrong audio indefinitely.
5. **Unsigned-install friction** — Gatekeeper/SmartScreen/Play Protect
   warnings suppress installs; partly external (certificates), partly
   fixable in-product (updater explanation sheet).

## Next steps

1. **Spike: playback E2E into an automated gate** (virtual audio sink in
   CI or scheduled self-hosted run; ~0.5–2h). Why now: de-risks everything
   below. Done when: a green scheduled run on a commit/PR is linked here.
2. **Schedule the 19 live tests** (cron workflow, isolated temp cache per
   docs/testing.md hermetic rules; ~0.5–1.5h). Done when: first green
   scheduled run + a deliberate-breakage drill shows the alarm path works.
3. **Per-track cross-source override** (YouTube-only toggle + matching
   fixtures incl. the documented J-pop case; ~1–2h). Done when: UI
   screenshot + tests proving the override sticks are filed here.
4. **Storage normalization behind fixtures** (~1–2h): copy a real v1.0.3
   install (sled DB + settings + downloads), migrate, verify counts and
   playback — only then touch `identity.rs`/platform hosts.
5. **Source-health runbook** (~0.5–1h): breakage signals, `yt-dlp` update
   cadence, per-source fallback order, in docs/troubleshooting.md.
6. **In-app updater info sheet (T27 Layer 2)** (~0.3–0.8h): explains the
   Play Protect prompt and checksum verification before the installer runs.

## Unknowns & decisions needed

- Unsigned macOS/Windows acceptable for the intended audience, or is
  signing budgeted? (Changes the release verdict, not the agent estimate.)
- Scheduled live-test job allowed to spend CI minutes/network quota?
- A real v1.0.3 install (anonymized) available as a migration fixture for
  step 4?
- Runtime behaviour of every row above: not verified — this was a static
  audit by constraint. A runtime pass (build, run, screenshot each journey
  on the current commit) would replace several “code only” rows.

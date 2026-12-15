# Receipts — Music0 (scope: public v1.0.3 open-source release, static audit)

Audit mode: **static** — no build or run was performed for this receipt, per
the owner's constraint. Runtime behaviour is inferred from code inspection,
dated screenshots/GIFs, CI history, and published release artifacts.
Commit audited: `2dd898b` (2026-12-03, current `main` at audit time).
Date: 2026-12-15.

## Verdict

Music0 is finished **as a public v1.0.3 release**: every core journey the
README promises has implementation behind it, and most also have a dated
artifact (screenshots/GIFs refreshed 2026-12-02, CI green on the audited
commit, published release assets). The Android APK is signed; desktop
packages for Linux/macOS/Windows are published but the macOS/Windows builds
are unsigned. What remains is not missing features —
it is proof/operations polish (getting the strongest tests into automated
gates, managing unofficial-source volatility, signing) plus a few accepted,
documented limitations. Judged against a *signed production product* bar
instead, it would not be finished: macOS/Windows builds are unsigned.

## Completion picture (denominator: 12 inventoried outcomes from the v1.0.3 promises in README/CHANGELOG — 7 with dated artifacts, 1 code-only, 3 partial, 1 strong)

Status = evidence basis in this static audit. "Dated artifact" means a
screenshot/GIF/release asset of that surface — not proof the underlying
behaviour ran in this audit.

| Promised outcome | Evidence basis | Evidence obtained | Remaining gap |
|---|---|---|---|
| Search/play (InnerTube + JioSaavn, tiered resolution, loopback streaming) | Code + dated artifact (search screens) | `musico_core/src/online/`; docs/online-stack.md; search + albums screenshots | Playback itself not captured/run (static audit) |
| Home/Radio discovery, detail pages | Code + dated artifact | Compose screens under `android/shared/.../ui/`; home/radio screenshots + GIFs (refreshed 2026-12-02) | — |
| Library, likes, playlists, downloads, LRU cache, Airplane Mode | Code + dated artifact (surfaces); Airplane playback code-only | Library/downloads/settings screens + screenshots; download stack in `musico_core` | Airplane-mode playback behaviour not artifact-proven |
| Lyrics Studio (synced, Cinema/Stage, tap-to-seek) | Code + dated artifact | Lyrics UI + lyrics-demo.gif, lyrics-cinema.png | — |
| Audio engine + EQ/gapless/speed | Code + dated artifact (EQ screen); engine behaviour code-only | `musico_playback` (decoder, queue, DSP EQ); equalizer screenshot | Gapless/speed behaviour not artifact-proven |
| Playlist import (Spotify/Apple/CSV/JSON/M3U) | Code + dated artifact (import screen) | `playlist_import.rs`; import-playlist screenshot | Live matching progress not captured |
| On-device recommender + Smart Mixes | Code only | `musico_recommender`; library/home-shelves screenshots show mix surfaces, not a recommender run | Recommender execution not artifact-proven |
| Android + Linux/macOS/Windows apps | Code + dated artifact (release) | CMP sources; **v1.0.3 release (2026-11-28) with 11 assets** incl. signed APK, .deb/.rpm/.AppImage/.flatpak/.dmg/.msi + SHA256SUMS | macOS/Windows **unsigned** (documented; Gatekeeper/SmartScreen friction) |
| Automated proof | **Partial** | 278 Rust `#[test]`s + 29 Kotlin tests; CI green (`2dd898b`, 2026-12-02) — but playback E2E needs a real audio device and is CI-excluded, and the 19 live-network tests are `#[ignore]` (manual only) | Strongest runtime tests are not in any automated gate |
| Failure/edge behaviour | Partial | README "Known limitations" is candid: heuristic cross-source matching (no per-track override), volatile unofficial sources, source-bounded quality | Wrong-take matches unfixable per-track today; source breakage response is manual |
| Data/storage hygiene | Partial | Data-storage docs; ROADMAP §3 names the `musico-online/musico-online` double-nested layout | Normalization/migration not done (data-loss risk if rushed) |
| Documentation | Strong | README, ARCHITECTURE, 7 ADRs, testing/release/online-stack deep dives, SECURITY, CONTRIBUTING | In-app Play Protect explanation sheet (ROADMAP T27 Layer 2) not built |

**Demo-ready:** all promised core journeys have implementation; all but the
recommender also have a dated surface artifact. None was runtime-verified
in this static audit.
**Finished for the agreed bar (public v1.0.3):** yes for the app itself;
the items below are polish/operations between "released" and "rock-solid".

## Agent time remaining

Roughly **3–10 agent-hours (likely ~6)** of agent work to close the proof /
operations gaps above — *uncalibrated* (no prior timing log; ranges come
from decomposing the remaining items with their verification work, not from
a universal size table; per-step sub-ranges are under Suggested next steps
and overlap (shared spikes/fixtures), so the total is not a plain sum).
Signing certificates/notarization, if pursued, are
**external elapsed time** (procurement + vendor → calendar days/weeks), not
agent-hours, and excluded above.

What would change these numbers: the CI audio-device spike (virtual sink vs
self-hosted runner) costing more than expected; the storage migration
touching real user `sled` databases; a YouTube extraction break landing
mid-work.

## Hell zone (project-specific)

1. **Unofficial-source volatility** — InnerTube shapes, Piped/Invidious
   instance health, and `yt-dlp` extraction all break without notice.
   Impact: playback itself. Uncertainty: high, recurring. This is the
   top operational risk, and today its detection is "a user reports it".
2. **Tests that can't run where CI lives** — playback E2E needs audio
   hardware; live tests need network + `yt-dlp` and have 240s budgets.
   Impact: the riskiest code paths regress silently between manual runs.
3. **Storage migration** — collapsing the double-nested data dir without
   losing anyone's sled DB, settings, or cached downloads. One-way door;
   needs fixture copies of real installs before touching code.
4. **Wrong-take persists silently** — heuristic JioSaavn matching has no
   per-track override, so a bad match plays the wrong audio indefinitely
   for that track.
5. **Unsigned-install friction** — Gatekeeper/SmartScreen/Play Protect
   warnings suppress installs from non-technical users; partly external
   (certificates), partly fixable in-product (updater explanation sheet).

## Suggested next steps

1. **Spike: get playback E2E into an automated gate** (virtual audio sink
   in CI or a scheduled self-hosted run; ~0.5–2 agent-hours). Why now:
   de-risks everything below. Evidenced by: a green scheduled run on a
   PR/commit, linked here.
2. **Schedule the 19 live tests** (cron workflow, isolated temp cache per
   docs/testing.md hermetic rules; ~0.5–1.5 agent-hours). Evidenced by:
   first green scheduled run + a deliberate-breakage drill showing the
   alarm path works.
3. **Per-track cross-source override** (YouTube-only toggle on the track
   action sheet + matching fixtures, incl. the documented J-pop case;
   ~1–2 agent-hours). Evidenced by: UI screenshot + tests proving the
   override sticks.
4. **Storage normalization behind fixtures** — copy a real v1.0.3 install
   (sled DB + settings + downloads) to a fixture, migrate, verify counts
   and playback (~1–2 agent-hours). Only then touch `identity.rs`/platform
   hosts.
5. **Source-health runbook** — current breakage signals, `yt-dlp` update
   cadence, per-source fallback order, in docs/troubleshooting.md
   (~0.5–1 agent-hours).
6. **In-app updater info sheet (T27 Layer 2)** explaining the Play Protect
   prompt and checksum verification before invoking the installer
   (~0.3–0.8 agent-hours).

## Unknowns & questions for the owner

- Is unsigned macOS/Windows acceptable for the intended audience, or is
  signing budgeted? (Changes the release verdict, not the agent estimate.)
- Is a scheduled live-test job allowed to spend CI minutes/network quota?
- Any real v1.0.3 install you can share (anonymized) as a migration
  fixture for step 4?

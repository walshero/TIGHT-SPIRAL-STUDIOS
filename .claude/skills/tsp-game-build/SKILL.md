---
name: tsp-game-build
description: >-
  Build, edit, or ship any Tight Spiral Studios (TSP) game or HTML surface. USE WHEN
  making a new game, changing an existing build (kireji-pond, arcade, en195-*, sandbags,
  funnybonies, any *.html in walshero/TIGHT-SPIRAL-STUDIOS), or when the user says
  "build", "ship", "push", "fix the game", or "tsp-game-build". Runs canon check before
  the edit and the studio gates after it, and refuses to report shipped until the live
  bytes match. DO NOT use for Confluence trunk files (Confluence lane owns them) or for
  prose docs with no HTML surface.
---

# TSP game build: canon in, gates out, bytes verified

This skill holds no rules of its own. Every rule already lives in the repo as a script
or as a section of CLAUDE.md. The skill is the ORDER they run in. If a step here and the
repo ever disagree, the repo wins: re-read it, don't defend this file.

## 0. Get the hub (any surface: chat, Code, Cowork)

    test -d ~/tsp/.git && git -C ~/tsp pull --ff-only \
      || git clone https://github.com/walshero/TIGHT-SPIRAL-STUDIOS.git ~/tsp

All scripts below run from `~/tsp`. Never run gates from a copy on the shelf; the shelf
is a cache and it lags.

## 1. Session start: the Aleph pass (once per session, before any edit)

    python3 resolve-canon.py --aleph

- Exit 3 or a BLIND list is normal from Python. Print the BLIND lanes BY NAME in the
  reply. Silence never reads as agreement.
- Standing HALTs in the output that you did not cause: report them in one line each,
  do not fix them unasked.

## 2. Before touching a named file: canon check

    python3 resolve-canon.py <file> --check <the-copy-you-are-holding>

Exit 1 = you hold a fossil. STOP and tell Matt which lanes disagree. Never pick the
newer, larger, or smaller copy by default. New files skip this step.

Also check `cross-lane-manifest.md` for the file's owner lane. TSP does not write
Confluence files.

## 2b. Director pass: a fresh helper signs before you edit

Founder rule 2026-12-15: "a director on every bud. And a producer." Every build, a fix
included, gets a card at `build-cards/<stem>.md` (`python3 build-card-gate.py --template
<file>`). Hand a fresh helper (a subagent, or another session) `build-cards/README.md`,
the game file and the change in one line. It reads the studio's own pieces for this game
(convening file, founder rulings, art bible, text bank), writes the DIRECTOR section and
signs it. You do not sign it yourself. Verdict HALT stops the build: take the reason to
Matt as one question. Build to the brief, and reuse the pieces it names.


Floors that are checked by the gates in step 4 (do not restate them in the build,
just meet them): single file, offline, no external hosts, no emoji, scene first with no
opening wall, comfort as a live corner control, >50% image, 18px type floor, 44px touch.

Floors the gates cannot see, so you must do them by hand:
- Version chip in the `<h1>` plus the same version in `<title>` and the build banner
  (CLAUDE.md: "Version on the surface").
- Status chip (Lab / In build / Live) in the `<h1>` (CLAUDE.md: "Status ladder").
  Promotion to Live is earned by green gates and a play, never by editing the chip.
- Founder words are primary source; machine prose is fallback for Matt to edit.
  The SABBATICAL PILE is never studio-facing
  (claude/founder-voice-provenance-manifest.md).
- Win sounds or reward effects: read the win-state research first
  (claude/WIN-STATE-AND-JUICE-RESEARCH-2026-09-26.md).

## 4. Preship: one command

    bash .claude/skills/tsp-game-build/preship.sh <file.html>

It runs the belt in one-file mode (ticks 1-14: comfort, offline, emoji, image floor,
voice, entry paint, touch, contrast sweep, intent, top floor), then
`preship-contrast-gate.py`, which the belt does not call, then the build card check
(the director section must be signed). Exit 1 means it does not ship.
Paste the HALT lines to Matt as they are. Do not argue with the measured number; fix the
build or put it in Lab.

## 4b. When the gates cannot open a browser: look in the cloud browser

Studio Eyes, Studio Fingers and the belt's render ticks need a local Chromium. Some
sessions (Claude Duet threads) have none, and the gates then go BLIND. BLIND is not green.
Before any link goes to Matt, do the look by hand (founder yes, 2026-12-13):

1. Push the build to `review/<file>.html` on the play lane, not the real filename.
2. Open https://walshero.github.io/tss-playtest/review/<file>.html in the session's cloud
   browser at 500x900 and again at 1280x800. Add `?v=<n>` to dodge the cache.
3. Score the first screen against studio-eyes-uncanny-audit (splash floor 9/10): art or
   board first, one large start control above the fold, no opening wall, nothing clipped,
   no empty top, no outside hosts.
4. Fix and repeat until it passes. Then copy to the real filename and push.
5. Send Matt the live URL with the two screenshots, and say what was not checked
   (390px width, 3x density, measured contrast and touch sizes).

## 4d. Studio-wide re-check: ask first, never on a schedule

Matt, 2026-12-18: "I don't want to burn credits needlessly prompt me when it's advisable
to run." So there is no recurring run of all play-lane games. A senses run of the one
build you just made is part of this build and needs no ask. A full run of every game
(`inputs[builds]=all`) happens only on Matt's yes. Ask in your report when it is worth it:
after a batch of fixes lands, after several new builds ship, or after an agent changes
in a way that could change verdicts. Say why and what it would show.

## 4c. Producer pass: sign the bytes that ship, before they go live

Fill the PRODUCER section of the card (the Project Manager in the producer chair):
`Ships md5:` of the final file, what it replaces, scope held, the ledger row, the next
action, the one founder question if any. A fix that grew into a rebuild or reopened a
settled decision is a SCOPE HALT. Then

    python3 build-card-gate.py --live <file.html>

must print PASS before the copy to the play lane root. Any edit after the producer signs
changes the md5 and voids the sign.

## 5. Push, then prove it arrived

- `./safe-push.sh <file> "<message>"` where git push works. Through a connector, pass
  `expect_total_bytes` with the local byte count.
- Then `./verify-push.sh <path>`. Say nothing about shipping until it prints clean.
  A green connector result is a claim, not proof (CLAUDE.md: "CHECKED IS NOT SHIPPED").
- Record the new hash: `python3 resolve-canon.py --row <file> <gate> <verdict> "<detail>"`
  and append the row to root FUNES-LEDGER.md in the same push.
- Belt runs re-record `reports/senses/*`. Do not commit those unless the change is
  about them.

## 6. Close the turn

End with the live URL written out in full (CLAUDE.md: "Always say where to play it").
Play lane: https://walshero.github.io/tss-playtest/ unless the build names another.
Then one line each: version, status chip, gate verdict, BLIND lanes.

## What this skill will not do

- Write a new rule in response to a failure. If something slipped through, the fix is a
  check in a gate script, landed in the repo, not a sentence here.
- Clear a HALT by relabelling, lowering a baseline, or editing a gate.
- Push to a lane another project owns.

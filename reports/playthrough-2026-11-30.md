# Playthrough Sweep — 2026-11-30

**Run:** 2026-11-30 11:11 UTC · repo commit `e628407` · agent `playthrough-agent.py` (reporter, always exits 0 — never a deploy gate)
**Surfaces swept (5):** index.html · arcade.html · choose-your-leader-v7.html · choose-your-leader-v6.html · the-tell.html
**Prior report:** `reports/playthrough-latest.md` @ 2026-11-23 (HTTP 200, 14,821 B) — 7 days back, a clean one-week diff
**Runner:** scheduled cloud routine, unattended. One invocation, exit 0. All five surfaces completed; none errored.

## Classification

| | count | detail |
|---|---|---|
| **NEW** | **0** | no finding line appeared that was not in the 2026-11-23 report |
| **FIXED** | **0** | no finding line cleared |
| **REPEAT** | **4 finding lines** | `index.html` DEAD BUTTONS (2) · v7 CLIPPED TEXT (3) · v7 DEAD BUTTONS (2) · v7 INERT TOUCHES (8) |

**Read this line and stop if you are busy:** no change since 2026-11-23. Every finding line is
last week's finding line, word for word. The one thing that did move is a *byte* change, not a
finding: **`arcade.html` was edited and still reports CLEAN.**

## The one thing worth your attention — a surface changed and the instrument stayed quiet

`arcade.html` is the only one of the five whose bytes moved: `95a6d717d4a6` → `537943279b95`.
Commit `a5e1d82` (2026-11-23 17:03 UTC, *"Self-contained cabinet: cabinet games and Rewilder link
only to the Cabinet (no Studio, Home or Lab); arcade drops its lab link and gains a jump to the
games; Rewilder v0.99"*) landed about six hours **after** last week's sweep ran at 11:11 UTC, so
last week's report described the pre-edit file and this one is the first look at the new bytes.

The edit is visible in the card exactly where you would expect it. Last week the first walked link
was `'How EN195 works: the cou'` (the `lab/en195-course.html` link); this week that link is gone and
`'Go to the games'` is walked in its place. Everything else about the card is identical, and the
verdict is **CLEAN — 8 clicks, end-reached, nothing mechanical to fix.** A nav rewrite that removes
one link and adds another is exactly the kind of edit that strands buttons, and none were stranded.
That is a real pass on changed bytes, which is worth more than the three clean runs on frozen bytes
that preceded it.

The other four surfaces are byte-identical to last week. Nothing else in this repo moved.

## Still unguarded, third week running — the 0px-box false positive

This is the third consecutive report to say this, so it is stated once and briefly. The CLIPPED
TEXT assembly in `playthrough-agent.py` (lines 649–654) still has **no `boxH > 0` condition**, and
line 242 still constructs entries with `"boxH": 0, "needH": 0`. The fault that made
`choose-your-leader-v6.html` report seven phantom clips on 2026-11-09 is dormant, not fixed.

It has now been dormant for three runs, which is the trap: it fired once on bytes nobody had
touched, and the next time it fires it may land on a file somebody *did* edit — exactly the case,
like this week's `arcade.html`, where a false clip reads as a real regression and costs a real
afternoon. One line at the assembly, skipping any entry whose box measures 0px, closes it.

## REPEAT — 4 finding lines, summarised not listed

- `index.html` — DEAD BUTTONS (2): `Studio`, `Home`. Unchanged bytes (`55be71998ace`), unchanged
  finding. Standing item, not a regression.
- `choose-your-leader-v7.html` — the known August set, unchanged and unsurprising: CLIPPED TEXT (3),
  DEAD BUTTONS (2), INERT TOUCHES (8) in world `#roomStage` (television, evening paper, telephone,
  doorway, bulletin, wall map). These are REPEATs until somebody fixes the build; their
  disappearance is the signal worth shouting about, and it has not happened. v7's clips carry real
  geometry — `(400px box, 417px of content)` — so unlike v6's phantoms these are credible.
- `the-tell.html` — 14 controls showed no DOM change on click, flagged `?` (LIKELY select-state,
  canvas/style redraw) and **not asserted dead**. Byte-identical card to last week. Still wants one
  pass by eye; the agent declines to call it either way and so does this report.
- `arcade.html` — CLEAN (see above, on new bytes).
- `choose-your-leader-v6.html` — CLEAN, unchanged bytes (`3e8388c22801`), 3rd consecutive clean run.
  The `click timed out on 'Sound'` note is present this week and was present last week; it is not a
  finding line and has not changed.

## Byte evidence — what actually moved

| Surface | md5 (12) | vs 2026-11-23 | size | findings |
|---|---|---|---|---|
| index.html | `55be71998ace` | unchanged | 60,956 B | DEAD BUTTONS (2) — repeat |
| arcade.html | `537943279b95` | **changed** (was `95a6d717d4a6`) | 38,441 B | CLEAN — first run on new bytes |
| choose-your-leader-v7.html | `98c3037f89d8` | unchanged | 1,585,968 B | CLIPPED 3 · DEAD 2 · INERT 8 — all repeat |
| choose-your-leader-v6.html | `3e8388c22801` | unchanged | 2,105,777 B | CLEAN (3rd consecutive, same bytes) |
| the-tell.html | `5312b9da8012` | unchanged | 50,673 B | 14 select-state controls, not asserted |

One surface moved this week, against zero last week. Repo `HEAD` advanced `0ee39e1` → `e628407`,
so other work landed in the repo as well — `arcade.html` is the only swept surface it touched.

## Run notes

- World scoping worked with no flags: v7's INERT TOUCHES resolved world `#roomStage` from
  `tsp-worlds.json` (the build does not declare its own). The line *"a sidecar world is never
  silent"* is expected and correct.
- All five surfaces carry `NO ROUTE` except v7, which has an entry in `tsp-routes.json` and reached
  **2 of 2 endings** (trust held, trust withheld). The other four are not route-checked at all —
  endings are unverified there by design, not by failure.
- No ledger row was written this week. Deliberate: the ledger is append-only, there are no NEW or
  FIXED findings, and a row saying "nothing happened" is the kind of noise that teaches people to
  stop reading the ledger.

## What to do with this, shortest path first

1. **Add the 0px-box guard to `playthrough-agent.py`** (CLIPPED TEXT assembly, ~lines 649–654): skip
   any clip entry whose `boxH` is 0. Third ask. One line.
2. **Look at `the-tell.html` once by eye** — 14 controls the agent will not judge. Five minutes
   settles whether there is anything there at all.
3. **The v7 set stays open** (3 clips, 2 dead buttons, 8 inert touches). Known since August, still
   the largest real defect pile in the sweep. Nothing new to learn from re-reporting it.

## Raw agent cards

Runs of identical lines are collapsed as `[xN]`; nothing else is edited.

```
PLAYTHROUGH AGENT — 5 game(s)

┌─ index.html
│  verdict: NOTES   clicks: 24   end-reached: yes   seed: 1
│  · NO ROUTE — no entry in tsp-routes.json; endings not checked for this build
│  ✗ DEAD BUTTONS (2): Studio, Home
│  · 'Cabinet' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Flok
V35

Night shift on' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Kireji Pond

Phrases dri' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Reading Lamp

Trade over' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Dress Rehearsal

Each sc' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'The Asking Room

Sit at ' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Sandbags

Cut the weight' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Choose Your Leader — The' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'The Arcade

Everything, ' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Workshop in a Box

Every' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'The iSLO Suite

Every ga' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'MASSBAY COMMUNITY COLLEG' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'ADVANTAGE RELOCATION · M' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'THE STUDIO ITSELF
The Ru' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'The Ferry Crossing' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Dress Rehearsal: Dramati' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Reading the Fireground' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'EN195 Creative Writing: ' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'everything in the lab' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'What this studio is' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'How it runs' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Back' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
└────────────────────────────────────────

┌─ arcade.html
│  verdict: CLEAN   clicks: 8   end-reached: yes   seed: 1
│  · NO ROUTE — no entry in tsp-routes.json; endings not checked for this build
│  · 'Go to the games' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Play Kireji Pond' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Play Reading Lamp' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Play Dress Rehearsal' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Play The Asking Room' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Play Sandbags' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Play Writerly Moves' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Dark mode' is an already-active toggle — skipped, not dead  [x12]
│  nothing mechanical to fix — ready for founder taste-play
└────────────────────────────────────────

┌─ choose-your-leader-v7.html
│  verdict: NOTES   clicks: 40   end-reached: yes   seed: 1
│  routes: 2 of 2 reached their ending
│    ✓ six eras, trust held (Some, then Mostly)
│    ✓ six eras, trust withheld (Not much)
│  ✗ CLIPPED TEXT (3) — laid out, then thrown away:
│      "The shelf" cut by 5px in div.walkbox (400px box, 417px of content) · after 'Walk the house'
│      "The back room" cut by 5px in div.walkbox (400px box, 417px of content) · after 'Walk the house'
│      "Touch the thing you were fixing" cut by 5px in div.walkbox (400px box, 417px of content) · after 'Walk the house'
│  ✗ DEAD BUTTONS (2): The shift
Ask for the hours you need
The, The back room
Touch the thing you were f
│  ✗ INERT TOUCHES (8) in world '#roomStage' (scope: #noticeRow button, #noticeRow [role=button]): The television, The evening paper, The telephone, The doorway, The bulletin, The wall map
│    the page changed but the world did not — text appeared outside the scene while the scene stayed byte-identical
│  · world '#roomStage' resolved from tsp-worlds.json — this build does not declare its own; a sidecar world is never silent
│  · 'Day' is an already-active toggle — skipped, not dead
│  · 'Text A' is an already-active toggle — skipped, not dead
│  · 'The television' is an already-active toggle — skipped, not dead  [x11]
│  · 'The evening paper' is an already-active toggle — skipped, not dead  [x11]
│  · 'The telephone' is an already-active toggle — skipped, not dead  [x11]
│  · 'The doorway' is an already-active toggle — skipped, not dead  [x11]
│  · 'The bulletin' is an already-active toggle — skipped, not dead  [x11]
│  · 'The wall map' is an already-active toggle — skipped, not dead  [x11]
└────────────────────────────────────────

┌─ choose-your-leader-v6.html
│  verdict: CLEAN   clicks: 40   end-reached: yes   seed: 1
│  · NO ROUTE — no entry in tsp-routes.json; endings not checked for this build
│  · 'Home' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Default' is an already-active toggle — skipped, not dead
│  · 'A' is an already-active toggle — skipped, not dead
│  · 'High contrast
On' is an already-active toggle — skipped, not dead
│  · 'Reduce motion
On' is an already-active toggle — skipped, not dead
│  · 'Colorblind cues
On' is an already-active toggle — skipped, not dead
│  · click timed out on 'Sound' — visible but not clickable in place
│  · 'Back' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Sound' is an already-active toggle — skipped, not dead  [x11]
│  nothing mechanical to fix — ready for founder taste-play
└────────────────────────────────────────

┌─ the-tell.html
│  verdict: NOTES   clicks: 40   end-reached: yes   seed: 1
│  · NO ROUTE — no entry in tsp-routes.json; endings not checked for this build
│  ? 14 controls showed no DOM change on click — LIKELY select-state (canvas/style redraw); VERIFY BY EYE, not asserted dead
│  · 'Studio' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Cabinet' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Back' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
│  · 'Home' navigates to another page (expected for a nav link) — returning to this file to keep testing it, not that one
└────────────────────────────────────────
```

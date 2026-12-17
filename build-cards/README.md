# Build cards: a director and a producer on every build

Founder ruling 2026-12-15, verbatim: "Of course I need a director on every bud. And a
producer." Then, choosing the plan: "Add both passes".

One card per game: `build-cards/<stem>.md`, rewritten each build (git keeps the history).
Blank card: `python3 build-card-gate.py --template <file.html>`.
The gate: `build-card-gate.py <file>` in preship (director signed), and
`build-card-gate.py --live <file>` before anything goes to the play lane root (producer
signed on the exact bytes that ship).

The gate checks presence and signature, never quality. Quality is the seats' job.

## The director pass (before any edit)

Seats (OS section 5.3 and the 2026-12-14 seats): the **Rhetorical Situation Director**
writes the situation brief; the **Creative Director** gives the spine verdict and holds
the HALT; the **Shot Director** sits when an image changes.

It is run by a **fresh helper that did not do the build** (a subagent or another session),
so the builder never grades its own work. Hand it this file, the game file, the proposed
change in one line, and nothing else from the build conversation. The helper:

1. Reads the studio's own pieces for this game, and names the ones it used:
   - the game file itself (its comments carry design intent and earlier rulings)
   - `convening/<BUILD>-CONVENING.md` if one exists
   - founder rulings for this file: `grep -i <stem> founder-vision/vision.jsonl founder-canon.md TSP_Ledger.md`
   - `art-bible.md`, `art-doctrine.md` for any visual change; `games-text-bank.md` for copy
   - the seat profiles in `tight-spiral-studio-os.md` (Creative Director, Shot Director,
     Rhetorical Situation Director, Project Manager)
2. Writes the DIRECTOR section: who sees this screen and what they carry in; what this
   moment must do to them; which studio pieces the builder must reuse; the game's spine in
   one line and the founder rulings it checked.
   From 2026-12-17 (card v2) it also fills the five lines in `DIRECTOR-CHECKLIST.md`:
   Target feeling (MDA), Freedom protected (freedoms of play), Heuristic sweep (H, A
   and L codes), Evidence (paths it looked at, ideally the senses bundle) and Bet and
   test (the change as a hypothesis a playtest could prove wrong). The gate refuses a v2
   card whose Evidence names no file or whose bet has no "If ..., then".
3. Says **Verdict: HALT** with the reason when the change breaks the spine, contradicts a
   founder ruling, says something the rest of the game does not, or adds an image that
   advances nothing (Shot Director's test: name what changed, are we pushed in on it).
   Run `python3 art-gate.py <file>` for any visual change: a scene that fails the art lane
   (founder ruling 2026-08-01) is a HALT however good it looks.
   A HALT goes to the founder as one question, never around him.
4. Signs: `SIGNED Director: <helper id>, not the builder, <date>`.

## The producer pass (before it goes live)

Seat: the **Project Manager in the producer chair** (SCOPE HALT). The builder may run it,
because it checks facts, not taste. It fills the PRODUCER section:
- `Ships md5:` the first 8 hex of `md5sum` of the file that goes live
- what live version it replaces, on which lane
- scope held: did a fix grow into a rebuild, or reopen a settled decision? If so, HALT
- the ledger row written (FUNES-LEDGER.md / BUILD-DEBT.md)
- the next action, and the one founder question if there is one (asked one at a time)

Then `python3 build-card-gate.py --live <file>` must print PASS before the copy to the
play lane root.

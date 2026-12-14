# CLAUDE.md — standing notes for this repo

## HOME REPO — founder ruling (2026-09-24)
- **This repo is the TSP home.** The 2026-09-21 tombstone retired only `confluence-TRUNK.html` here, not the repo. `walshero/tss-playtest` is a MIRROR (and the Confluence trunk): land games here first, then copy to playtest.
- **`arcade.html` is the EN195 Arcade.** Every date lives in the `TERM` and `DUE` block at the top of its script; update that block each semester from the Course Schedule and touch nothing else. The August cabinet is kept at `lab/arcade-creative-writing-2026-08.html`.
- **`lab/` holds games still in progress** (`lab/index.html` lists them). Files that gates, ci or studio-belt reference stay at root and are linked from the lab with `../`.
- **Titles:** "Dress Rehearsal" with the splash line "AN EN195 GAME". Kireji Pond carries the Still water lever (founder-directed; not a comfort wall).

## THREE MODES, ONE BUTTON — founder ruling (2026-10-13), amends the 2026-08-29 pause
**Founder: "Remove comfort control and label and focus on 3 best modes for each game
including light and dark. Row K just a dark toggle button for states."**
- Each game ships **three modes on one icon-only button** (no visible label, no word
  "comfort"): Light, Dark, and one more chosen per game. Shipped 2026-10-13: Sandbags,
  Kireji Pond and The Asking Room cycle Light, Dark, Sharp (high contrast); Reading Lamp
  keeps Paper, Dim, Night. The button's aria-label names the current mode and the next one.
- **Row K is the exception:** one dark toggle, nothing more.
- The standalone Comfort Control (`comfort-control.html`, the "- O +" five-state spec) is
  retired. Everything below about walls still holds: no preference panels, no text-size rows.

**There is no studio default palette (founder, 2026-10-13: "Rewrite palette default").**
The art seats pick each game's palette fresh; the floor is a contrast number, not a hue.

**Most files are single-file and offline** (founder, 2026-10-13: "most files are single
file offline"). That is the usual shape, not a limit on any single design.

## COMFORT WORK WAS PAUSED — founder ruling (2026-08-29), still standing except as amended above
**No build asks the player about their preferences. No comfort button, no light row, no
text-size row, no legibility panel. No walls.**

**Palette is PER GAME** — a game's palette serves the game (CYL's era ladder is canon), and
the **Colour & Palette Lead** owns it. What is universal is the absence of a wall, not the
hue. Per-game palette work is NOT paused.

**The universal home is NAVIGATION:** top of every game `<header class="se-chrome">` carries
**Studio** (`index.html`) and **Cabinet** (`arcade.html`); bottom `<nav class="se-rail">`
carries **Back** and **Home**. The bottom rail is already right on ~63 surfaces; the top
needs Cabinet added in the same header the Comfort button is cut from — one edit, not two.

- **Do not start** a type-scale experiment or comfort-kernel version. Light modes are
  unpaused only for the three-mode rule above (founder, in writing, 2026-10-13). Per-game
  palettes were never paused.
- **Delete the WALL, never the KERNEL.** The wall is the UI that asks. The kernel is the
  CSS that responds to `data-light` and holds the contrast floor — `comfort-gate.py`
  measures the kernel and never clicks a control, so removing walls keeps the belt green.
  Proven 2026-08-29 on `choose-your-leader-nixon-slice.html`: wall out, gate still passes.
- **The default must now be excellent**, because the player has no escape hatch left.
- **Confluence is exempt** — dashboards may keep preference controls.

Full ruling and the scope note (two dialects, 67 surfaces, 4 above the 1 MB ceiling):
`tight-spiral-studio-os.md` §3.1.1.

## Cost discipline — HIGH PRIORITY, standing (2026-08-07)
**Matt pays for this out of pocket, as a teacher.** Credit usage is a real constraint on
every session, not an afterthought — this already burned a monthly spend limit mid-session
on 2026-08-07 (a 5-agent parallel consultation fleet died before producing any output).
Default posture from here forward, every session, no exception:

- **Default model: the cheapest tier that can do the job.** Do not assume Opus. If a
  session opens on Sonnet, stay there — only ask to escalate when a task's reasoning
  depth genuinely needs it, and say why in one sentence.
- **No parallel subagent fleets without asking first, and a cost estimate before asking.**
  Each parallel Agent/Workflow spawn pays full context overhead again — system prompt,
  tool schemas, re-grounding reads — so 3-5 agents can run 5-10x the cost of one inline
  pass at the same depth. Before spawning more than one subagent, or any Workflow call,
  give a one-line estimate (agent count, rough token order of magnitude) and get a
  go-ahead — unless Matt has already said to run full speed on that specific task.
- **Prefer inline work over subagents whenever the session already holds the grounding.**
  If the answer is reachable by reading or grepping a few files directly in this
  conversation, do that. Don't spin up an agent to re-derive context already in hand —
  proven cheap and sufficient on 2026-08-07 (a 5-seat panel run inline on Sonnet, after
  the same panel as five parallel agents had failed).
- **Scope sweeps to what changed; don't default to the full corpus.** A full-corpus gate
  sweep (100+ surfaces × several gates × multiple viewports) is expensive per run. Run it
  against changed files first. Only sweep everything when something structural moved (a
  gate's own teeth, a threshold) that could affect files outside the changed set.
- **Don't re-read a large file already summarized in this session's context.** Grep for
  the specific section instead of reading a 2,000+ line doc end to end a second time.
- **When in doubt, quote the budget before spending it — not after.** State the estimated
  scope (agent count, sweep size, rough token order of magnitude) before committing,
  the way a contractor quotes before starting work, not after the invoice.

This is not a call to work slower or timider. It is matching the tool to the job, and
asking before reaching for the expensive tool when a cheaper one would do the same work.

**Reaffirmed 2026-08-08, standing preference — factor this into every turn, not just
big ones.** Matt's own words: *"Don't stray from optimal work, but factor account
credit usage or I get locked out."* Two things, both true at once, neither cancels
the other:
- **Quality doesn't drop.** This is not permission to cut corners, skip verification,
  or ship something worse to save tokens — "optimal work" stays the bar on every task,
  including the ones in this file (belt runs verified against the literal PASS/HALT
  line, gates self-tested, nothing landed unverified).
- **But the account-lockout risk is real and already happened once** (2026-08-07,
  mid-session). So the check above the checks: before any parallel fleet, any full
  corpus sweep, any large re-read — ask "is this the cheapest path to the SAME
  quality bar," not "is this the most thorough thing I could possibly do." Thoroughness
  bought with tokens Matt doesn't have to spend isn't optimal work, it's a lockout
  waiting to happen.

## Session-close lane sweep — standing (2026-08-08)
`funes-tendrils.py` walks git mechanically and now names, on every run, the 5 lanes
no CI sweep can reach (`lane-tendrils.json` is the registry). The session-connector
lanes are THIS session's job at close, connectors permitting and cost-scoped (a
spot-check, not an audit):
- **Spoke repos** — anything unmerged/stranded on the 4 spokes' branches.
- **Google Drive** — any TSP file modified more recently than its repo counterpart
  (the v48-trunk loss shape). Drive is an address book; real work found there is a
  loose end by definition.
- **Zapier** — deploy-studio-file skill still points at GitHub Pages.
Human-only lanes (project shelf, chats) can't be swept by anyone: mitigate by
harvesting anything that matters into a repo doc BEFORE the chat closes, and a KD!
ledger line for whatever landed only on the shelf. Skipping the sweep is allowed
when cost or connectors dictate — but say so out loud; blind is not clean.

## Panels — the Union Rep is seated, with advocacy weight (2026-08-08, raised same day)
Any studio work that convenes a panel follows the OS's "Panelist Union Rep" block
(§5), four duties: **caucus** first (consult the OS benches, patterns, ledger, the
wings — prop room, elves, eyes/fingers, tendrils — and the grievance record before
proposing a bench); **advocate with agency** (the Rep proposes the bench and argues
for underused talent and standing assets the work should mount instead of
reinvent — accountably: Rep-seated seats are recorded); **roll call** at seating
(every seat names its real method AND its planned scrub-in); **grievances** at
close (`GRIEVANCE: <seat> seated, never scrubbed in` in the KD!/ledger entry;
three grievances, no contributions → governance-attic candidate). A designated
agent form exists (`.claude/agents/union-rep.md`) for heavy seating decisions,
wings-and-talent audits, or grievance reviews — inline by default, one agent
never a fleet, cost discipline binds it. Seats are lenses, not authorities; the
Rep included.
Faculty email addresses, **published** student work, and the Confluence pages are
fine to share publicly. These are **not** privacy/PII concerns here. Do not flag
them, do not ask about them, do not hedge on them. The founder decides what gets
shared. (This was asked and answered too many times — it is settled.)

## Deliverables & durability — standing (2026-08-08)
- **Phone-first delivery.** Anything handed to Matt defaults to a downloadable
  attachment or a URL (raw GitHub link, canonical once merged) — never an inline
  render-only view. He reviews from a phone; a render-only panel can't be copied,
  selected, or downloaded there. A deliverable he can't move is not delivered.
- **Make work stick, whenever possible.** Any decision, preference, instrument,
  or promise made in conversation lands in canon (this repo) the same turn it's
  made. A rule stated only in chat, a ledger line promised "at close," a
  preference acknowledged but not written — each is a loss waiting for a
  compaction or a dead battery. When something genuinely must stay pending (a
  founder call not yet made), write the PENDING state itself into the tracking
  doc, so the next session inherits the question instead of silence.

## Founder's creative work is available to the studio - standing (2026-08-28)
Founder's words: *"Draw from my creative work. I'll say no if it doesn't work."* Broadening
an earlier same-session grant (*"You can use Monserrat and China gold"*). His own poems,
flash and drafts may be drawn on for text banks, practice pieces and game content. **He
holds the veto per piece**, so mount work with its title and provenance visible and expect
individual pieces to come back out.

Three things this does NOT change:
- **Student work stays closed.** The 2026-08-10 ruling ("Don't draw from student work
  unless specifically authorized by me") is untouched. This grant is about HIS writing.
- **Reproduce exactly, slips included.** Several pieces are drafts. Do not silently correct
  a tense slip, a doubled word or a missing quotation mark; those are often the most useful
  thing in a practice piece, and correcting an author's draft without asking is the machine
  overwriting the author.
- **Name the draft as a draft.** A piece shown to students as a finished exemplar when it is
  a club-session draft teaches the wrong lesson, which is the same defect flagged in the
  Station Seven "Model Text" file.

Source: the *Creative writing club* folder in Drive. Five pieces are mounted in
`claude/LENS-REGISTRY-AND-PRACTICE-BANK-2026-08-28.md` (§B5).

## Always say where to play it - founder rule, standing (2026-08-29)
**Founder's words: *"Always tell me where to play and give link. Always."***

Every turn that produces or changes a build ends with **the live URL, written out in
full**. Not "it is pushed." Not "it is on main." Not a file card, not an artifact, not a
promise to send one. The URL itself, in the reply. A build the founder cannot reach is a
build that does not exist, and "landed on main" has now been mistaken for "shipped"
enough times in this repo to have its own ledger entry.

**THE PLAY LANE: `walshero/tss-playtest`, branch-mode Pages.**
**https://walshero.github.io/tss-playtest/** and the root `index.html` there redirects to the
Cabinet (`arcade.html`). Founder 2026-11-23: *"Make the cabinet self-contained. Links to the games but not studio
or lab."* The old root (Dessert Tray v11.1) is buried: it stays at `funnybonies/index.html`, unlinked. The six
cabinet games and Rewilder carry Cabinet links only (no Studio, Home or Lab), which amends the NAVIGATION rule for them. Stood up 2026-08-29 because the main repo's Pages had been dead
since 08-12 and the founder had no way to open his own game.

Why a second repo rather than fixing the first, which is the obvious objection:
- **Branch-mode Pages needs no workflow at all.** No Actions run, no floor job, no belt.
  Push a file, it is live in about a minute.
- **It cannot be blocked by another lane's debt.** The structural bug in the main repo is
  that `deploy: needs: floor` runs the belt over the WHOLE corpus, so one HALT anywhere
  stops the site for every project. A playtest lane must never inherit that.
- **The main repo's CI cannot be repaired from a session anyway.** The connector token
  carries no `workflow` scope, so any write to `.github/workflows/` returns 404. Fixing
  `floor.yml` is a founder-on-github.com job, which is the screen-hunting this studio
  exists to remove.

**It is a publishing surface, not a second canon.** Canon stays here. Push to canon
first, then mirror with `copy_files_between_repos`, which moves bytes machine to machine
instead of retyping them into a tool call, then verify the blob hashes match on both.

**Delivery lanes, ranked by what actually works, measured not assumed:**
1. The playtest URL above. The only lane confirmed to reach him.
2. `SendUserFile`. **FAILED 2026-08-29**, founder's words: *"I can't manage these html
   files you drop. Won't play."* Never route a playable through a file card.
3. claude.ai artifact links. **FAILED 2026-08-27**, *"Doesn't open."* Cause unknown and
   untestable from a session sandbox.
4. The main repo's own Pages. Dead since 2026-08-12, and **the cause is not the belt**:
   the floor workflow does not fire on pushes at all, so there are no runs to fail.
   Reading the belt locally will never show this. Ask GitHub what deployed.
5. Raw GitHub serves `text/plain`, so it never plays. Drive is archive only.

## Art: the studio-cut lane is open - founder rule, standing (2026-08-27)
Founder's words, asking for a game: *"And we want art."* The MJ lane closed 08-13 and
licensed photography cannot ride in an offline single-file game, so for two weeks the
only compliant build was a build with no art. `art-gate.py` now has a THIRD lane:

- **STUDIO-CUT** - art cut in the studio, marked `data-art-class="studio-cut"`, and
  **proved by `art-execution-gate.py`** rather than by its own label. art-gate runs the
  execution gate on the file and HALTs if it HALTs, measures no scene, or cannot open a
  browser. A marker that clears a gate by being present is a gate gone blind.

This is not a reversal of the 08-01 ban. That ban was a proxy for a quality bar nobody
could measure; the execution gate measures it now (type dominance, cross-hatch, flat
layers). Bad hand-cut art still does not ship - it now fails for being bad rather than
for being hand-cut. Full ruling: `claude/RULING-STUDIO-CUT-ART-LANE-2026-08-27.md`.

## Status ladder - founder rule, standing (2026-08-27)
**LAB is a real status and most builds belong in it.** Founder's words: *"Many games
have to be placed in lab status. All the cliche cowpath games - put in lab not as done
game."*

The ladder, in order: **Lab** (real, playable, an experiment kept on the bench on
purpose - allowed to fail the gates) -> **In build** (worked on right now) -> **Live**
(playable end to end, gates green, the studio stands behind it) -> **Full production**
(the measured state in `production-gate.py`).

Two rules that bind:
- **State the status on the surface, not only on the face.** A `.tsp-lab` chip inside
  the `<h1>`, same position and style floor as the version chip. A player who opens a
  build from a bookmark never sees index.html.
- **No promotion by relabelling.** A Lab build reaches Live when the gates go green and
  somebody plays it, never by editing a chip.

Full ruling, the ladder table, and the PENDING sweep question: `claude/RULING-LAB-STATUS-2026-08-27.md`.

## Version on the surface - founder rule, standing (2026-08-23)
**Every build states its version beside its title, on the screen.** Not only in a commit
message, not only in a file comment. Founder's words: *"From now on, include version
numbers clearly on app next to title."*

The pattern, as shipped in `funnybonies/index.html` v8.1:
- a `.ver` chip inside the `h1`, e.g. `<h1>Funny Boney's Factory <span class="ver">v8.1</span></h1>`
- the same version in `<title>`, so a screenshot identifies its own build
- the same version in the file's build banner comment
- all three must agree; a build that disagrees with itself about its version is worse
  than one that says nothing

Style floors still bind: the chip is 20px, uses `--hot-ink` (which clears 4.5:1 on paper
and on the dark ground), and never wraps away from the title.

**Why it is a rule and not a preference:** a version you cannot see from the phone you are
holding is a version nobody can report a bug against. The founder reviews on a phone, often
from a bookmark, sometimes against a stale CDN copy. Without a visible version there is no
way to tell "this build is wrong" from "I am looking at last week's build" - which is
exactly what happened on 2026-08-23, when v8 sat on main for a day while the live site
served v7 and nothing on either screen said which was which.

TICK 12 CANDIDATE (not built): a grep for a version token beside the title. Deliberately
not built the same day as TICK 11 - the recursion loop's rate governor allows one graduation
per build, and TICK 11 graduated 2026-08-22.

## Deploy lanes
- **git / GitHub Pages is the primary lane.** Ship here by default.
- **Netlify is one-off sharing only** — nothing the studio depends on. Prefer git
  over Netlify whenever there is a choice.
- The Zapier "deploy studio file" skill also targets GitHub Pages.

## What the studio is (as of 2026-07)
- The **studio is the engine**; specific assets are downstream deliverables with
  their own distribution points. Current phase: **proof of concept**.
- Focus is ~**9:1** — building the studio (engine / OS / quality tooling) over
  individual asset builds.
- The engine's moat is the quality layer: the ratchet, Studio Eyes (render), and
  Studio Fingers (touch).

## Face
- `index.html` accounts for **every** page in the repo — nothing is orphaned.
  Keep it that way: new pages get linked from the face.
- **Slim face, founder approved 2026-10-15 ("Go" on `studio-assessment.html`).** Ten room cards
  (Flok, the five EN195 Arcade games, CYL v7, the Arcade, Workshop in a Box, iSLO), the client
  slab, one "On the bench" line. Paused games live in the folded full shelf's **Paused** list,
  files untouched, Lab tags unchanged. Exception to the orphan rule, by design: Soundings,
  Warriors Fantasy Arcade and Repos are personal and are not linked from the public face.

## Voice — settled
- **No invented or inflated claims.** Use the founder's actual words; if a claim isn't
  in his docs or this session, don't write it.
- **Make NO claim about blind players being able to play the games.** There is no playtest
  or evidence behind it and the founder does not assert it. Do not write that a blind
  player/student "can play," that their version "is the game," or that blind and sighted
  players "play the same way." The only defensible framing is the founder's retinitis
  pigmentosa and an accessibility-first design *intent* — never an outcome claim about blind play.
- **Pull back on disclaimers as a rule** — hedges, caveats, safety-flags, "note:" asides,
  in prose and in files. Say the thing plainly. Caveat only when it is load-bearing.

## Canon vs shelf — settled (2026-08-03)
- **The Claude Project shelf is a CACHE, never the finish line.** A deliverable that only reached the shelf is NOT done — the shelf lags this repo and is not canon.
- **Default to canon.** Land docs, decisions, and builds in this git repo via the "deploy studio file" skill: the authenticated GitHub connector — `get_file_contents` for the SHA, `create_file` / `apply_patch_to_repo_file` / `append_chunk_to_repo_file` to write, then raw-verify. `git push` from a session container is blocked (403); the connector is the working lane and needs no open tab.
- **Never end on a "ready-to-paste" handoff** when the connector can land it. Paste-handoffs die by closed tab or dead battery. Write it to canon, verify the bytes, then tell Matt what landed.

## THE SENSES ARE ONE COMMAND - standing (2026-10-13, Flok SWOT)
Before any game build reaches the founder: `bash studio-senses/senses-run.sh <build>`, then the
`senses-seats` agent on its bundle. Never a hand-picked gate list: Flok v27 shipped "all gates
green" on three chosen gates while Studio Eyes HALTed it, and v25-v27 shipped with the core verb
below the fold because every gate read first paint. Belt tick 13 runs the same command on changed
game builds. Why, with evidence: `claude/STUDIO-SENSES-SWOT-2026-10-13.md`.

## BRIEF FIRST, ONE SCROLL TO THE VERB - founder ruling (2026-10-14, Flok v33)
Founder: *"Right now the screen is loading with this text ABOVE the top of the screen. Let's make
the strategy first, its own screen... gold background and compelling graphics to prompt the
lesson. Then, when the player taps away the lesson brief is at top and scrollable to the feed."*
- A play screen opens at its brief and **never scrolls itself**. One scroll to reach the verb is
  allowed; after that, taps must never move the page (fingers-play P1, amended).
- What must share ONE screen is the phone down to the verb, so a player scrolled to the verb
  sees the whole post and its result (feedback-floor F1-F3).
- Flok's strategy lives on its own gold Playbook card before each assignment.

## NO EMPTY SPACE AT THE TOP - founder rule, studio-wide (2026-10-15)
Founder, opening Flok on his phone: *"Why does it load with empty space at top? That should be a
studio wide no-no."*
- A page opens on content: the Studio/Cabinet bar, then the game. No row of its own for status,
  no loose stamp lines, no text painted over by a decorative layer.
- **Lab status rides in the bar** as a `.tsp-labchip` ("LAB") inside `.se-brand`, not as a band
  above it (the band was buried under Flok's fixed scene layer). This amends the status-ladder
  "state the status on the surface" rule's placement, not the rule.
- Arithmetic: `studio-senses/top-floor.py` (T1 buried text in the top 140 px, T2 dead top over
  48 px). In senses-run.sh and belt tick 14 (every changed page). Known HALTs: the four cliche
  games ("Turn sideways" hint over the top; Cliche Cabinet's portrait wall).

## MESSAGES NEVER COVER THE MOVING CHARACTER - founder rule, studio-wide (2026-11-10)
Founder, playtesting Headwaters: *"Messages that block the character in movement are a no-no across games."*
- No text (toast, hint, label, status pill, invitation) may sit over the player character while
  it moves. Messages step out of the way (move or hide) on the frame they would touch it, and a
  following camera keeps the character in a band clear of the bars and the message line.
- Speed is the trap: a camera that leads the direction of travel pushes the character toward
  the top of the screen, where messages live. Headwaters v0.4 passed ten seconds of slow play
  and still failed at chute speed.
- **The check:** `studio-senses/player-clear.py <build>`, step 3 of
  `.claude/skills/tsp-game-build/preship.sh`. A game exposes `window.__tspPlayer()` (the
  character's on-screen box), and should expose `window.__tspToast(text)` and
  `window.__tspScenes` / `window.__tspScene(name)` for its fast stretches. The gate steers the
  game at phone size, fires messages, and HALTs on any overlap while the character moves. A game
  with no hook reads **NOT ARMED** by name, never clean. First armed game: Headwaters v0.5.
- Existing games are not yet hooked (not swept on 2026-11-10, cost discipline); each gets its
  hook the next time it is built.

## NO OVALS AS STAND-INS - founder rule, studio-wide (2026-11-26)
Founder, on Rewilder v1.14: *"Remove the ovals at the bottom of the waterfall. Ovals are poor abstract subs. For anything."*
- Never draw a plain oval, ellipse, disc or blob to stand in for a thing (foam, gravel, leaves, splash, a lake feature).
  Draw the thing, or draw nothing. Removed so far: the cream redd disc, the falls foam scraps, the locust leaflet ovals.
- Ovals that ARE the shape (an eye, a wheel, a body part built from cut paper) are not stand-ins.
- Existing builds are not yet swept (cost discipline); each gets checked the next time it is built.

## CHECKED IS NOT SHIPPED - standing, non-negotiable (2026-08-27)

**Never report a push as landed on the strength of a connector's success message.**
A green result is a claim about what a tool did. It is never proof of what arrived.

The procedure, every connector write, no exceptions:
1. **Assert on the way out.** Pass `expect_total_bytes` with the byte count of the
   verified local file. The connector refuses the write on a mismatch. This already
   saved a recovery push that was 63 bytes short of the file it claimed to be.
2. **Compare on the way back.** Run `./verify-push.sh <path>...`. It fetches the
   remote and compares content hashes against the verified local file. Content
   identical or it HALTs.
3. **Say nothing about shipping until step 2 prints clean.**

**Why this is a rule.** On 2026-08-27 a connector write sent the literal string
`PLACEHOLDER` as file content and destroyed `funnybonies/index.html` on main. The write
succeeded and returned a commit sha. Nothing objected, because every gate in this repo
grades a file in a working tree and none of them can see the moment of transmission:
`git push` is blocked from the sandbox, so bytes are RETYPED into a tool call rather
than moved mechanically.

**The failure class, which this repo hit four times in three weeks:** the 18 day deploy
outage (checked the belt, not the live URL), Site Watch reporting SUCCESS over a stale
site (checked liveness, not freshness), seven Funnybonies builds passing every tick while
being the wrong game (checked the artifact, not the intent), and PLACEHOLDER (checked the
local file, not the bytes sent). **The thing that was checked was not the thing that
shipped.** Full account: `TSP_Ledger.md`, 2026-08-27.

**Corollary, and it generalises past the connector:** for anything that leaves this
sandbox, verify the ARRIVED artifact, never the sending. Landing bytes on main is not
shipping, so check the live URL. Publishing an artifact is not rendering, so confirm it
opens. This is the belt's oldest law pointed one step downstream: a gate that has gone
blind must never read as clean, and a gate that was never looking at the shipped
artifact was blind the whole time.

**Not a belt tick, on purpose.** The belt reads files in a tree and cannot see a tool
call. Not every lesson becomes a tick; some failures live outside what the belt can look
at, and pretending otherwise produces gates that grade the wrong thing.

## NO RENDER, NO LINK: the cloud-browser look - founder yes, standing (2026-12-13)
When a session cannot run Studio Eyes (no local Chromium, as in Claude Duet threads), the
build still gets looked at before the link goes out: push to `review/` on the play lane,
open it in the cloud browser at 500x900 and 1280x800, fix the first screen, then promote.
Steps: `.claude/skills/tsp-game-build/SKILL.md` step 4b. Why: Rewilder v1.22 and v1.23 and
three Xenos builds (Dec 13) reached Matt with nobody having seen them; the Triangulate
start card was clipped with Start hidden on a phone.

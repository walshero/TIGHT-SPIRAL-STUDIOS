# BUILD CARD: close-the-loop.html
CHANGE: Adds an illustrated opening panel (an inline SVG scene) to the first screen, so the opening is more than half image (commits a10fba0 and 5d53aef, already live; retrospective director pass).

## DIRECTOR
Seats: Rhetorical Situation Director (brief), Creative Director (spine, HALT); Shot Director if an image changes
Who sees this screen: A MassBay faculty member or program reviewer whose scoring is already done, arriving with a year of ISLO #1 or #5 results to turn into a program-review report; low-vision readers need the outcome picker reachable without wading through decoration.
What the change must do: Make the reader feel the hard part is over and the useful part begins: what the results say and what will change, then send them to the first decision, picking ISLO #1 or ISLO #5.
Studio pieces reused: close-the-loop.html (tsp:outcome, tsp:correction comments, outcome picker, report sections); TSP_Ledger.md rows 381-394, 471, 526; founder-vision/vision.jsonl FV-008; art-bible.md sections 1, 3, 4; art-doctrine.md; art-gate.py; no convening file exists for this build.
Spine and rulings checked: Spine: the scores become actions that change teaching, on the real rubric. Shot test: the scene shows a dashed trail circling a hill lake past four flags and returning to its start, a fair literal picture of the assessment cycle and of the title, so the image agrees with the game; it does not push toward the picker, which is acceptable for an establishing panel. Material law: art-gate.py passed this file at a10fba0^ and HALTs it now (unprovenanced inline scene SVG, no data-art-class="studio-cut", no teaspoon/SSG provenance in the aria-label), which contradicts the founder art rulings of 2026-08-01 and the 2026-08-27 amendment and art-doctrine.md. FV-008 ("Must have >50% images") is still not met: the scene is a 240-300px band on a phone and a 34% column inside a 760-900px wrap on a desktop.
Notes for the builder: Keep the scene idea and the opaque plate. One fix: mark the scene data-art-class="studio-cut" with SSG/teaspoon provenance in its aria-label and clear art-gate.py and art-execution-gate.py. While in there: the trail itself still paints with --brass-ink and the lake ripples with --paper (text tokens; 5d53aef missed inline styles); the four unlabeled flags include a red one, which reads as 'red flag in your results', so drop it or make the flags one colour; consider letting the trail end a step higher than it began (a spiral, the studio mark), since the copy is about what changes.
Verdict: HALT - spine is sound (the loop is the title made visible), but the unprovenanced inline scene SVG fails art-gate.py, contradicting the founder art law; clears with the lane mark below
SIGNED Director: director-helper-A, not the builder, 2026-12-15

## PRODUCER
Seat: Project Manager in the producer chair (SCOPE HALT)
Ships md5: <first 8 hex of md5sum of the file that goes live>
Replaces: <what live version this replaces, and on which lane>
Scope held: <yes, or what grew and why it is still one build>
Ledger: <FUNES-LEDGER / BUILD-DEBT row written, or why not>
Next action: <the one next action, not the next project>
Founder question: <none, or the one question, asked one at a time>
Verdict: PASS
SIGNED Producer: <session>, <YYYY-MM-DD>

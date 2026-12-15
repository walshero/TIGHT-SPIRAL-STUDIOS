# BUILD CARD: update-the-model.html
CHANGE: Adds an illustrated opening panel (an inline SVG scene) to the first screen, so the opening is more than half image (commits a10fba0 and 5d53aef, already live; retrospective director pass).

## DIRECTOR
Seats: Rhetorical Situation Director (brief), Creative Director (spine, HALT); Shot Director if an image changes
Who sees this screen: A MassBay student in a natural-science course (iSLO 4), arriving with everyday beliefs such as the 10% brain or the full moon, and possibly braced to be told they are wrong.
What the change must do: Make the student feel that changing their mind by the right amount is the skill, then send them to the first belief, The Drop Test, to state a prior and name the test.
Studio pieces reused: update-the-model.html (tsp:mechanic comment: state a prior, pre-register, meet evidence, update); TSP_Ledger.md rows 370, 471, 526; founder-vision/vision.jsonl FV-008; art-bible.md sections 1, 3, 4; art-doctrine.md; art-gate.py; no convening file exists for this build.
Spine and rulings checked: Spine: being right first is not the skill, updating honestly by however much the evidence earns is. Shot test: the scene shows a balance beam tilted a measured 14 degrees from a dashed line where it used to rest, a large belief stone rising as small evidence stones gather; that is the update itself, proportional rather than a topple, and it is the clearest of these panels. It does not show naming the test in advance, which the rail and cases carry. Material law: art-gate.py passed this file at a10fba0^ and HALTs it now (unprovenanced inline scene SVG, no data-art-class="studio-cut", no teaspoon/SSG provenance in the aria-label), which contradicts the founder art rulings of 2026-08-01 and the 2026-08-27 amendment and art-doctrine.md. FV-008 ("Must have >50% images") is still not met: the scene is a 240-300px band on a phone and a 34% column inside a 760-900px wrap on a desktop.
Notes for the builder: Keep the beam, the dashed rest line and the partial tilt. One fix: mark the scene data-art-class="studio-cut" with SSG/teaspoon provenance in its aria-label and clear art-gate.py and art-execution-gate.py. While in there: the rest line paints with --ink-3, the graph with --cool-ink and the grid with --rule inline, all text tokens 5d53aef missed; the red (warn) evidence stone reads as 'error', so use the scene palette's neutral stones.
Verdict: HALT - spine is sound (a measured tilt is the update), but the unprovenanced inline scene SVG fails art-gate.py, contradicting the founder art law; clears with the lane mark below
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

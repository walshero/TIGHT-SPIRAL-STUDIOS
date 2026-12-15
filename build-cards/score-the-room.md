# BUILD CARD: score-the-room.html
CHANGE: Adds an illustrated opening panel (an inline SVG scene) to the first screen, so the opening is more than half image (commits a10fba0 and 5d53aef, already live; retrospective director pass).

## DIRECTOR
Seats: Rhetorical Situation Director (brief), Creative Director (spine, HALT); Shot Director if an image changes
Who sees this screen: A MassBay faculty scorer or student learning to score oral communication on the AAC&U rubric, arriving to read four described deliveries; some carry worry that oral scoring punishes accent, which the page answers in words.
What the change must do: Make the reader see that a talk is a speaker and a room, not just words, then send them to the first delivery, The Career Switch, to read and score.
Studio pieces reused: score-the-room.html (tsp:design comment: scores described delivery, never accent or dialect; closing slab 'what the room is really measuring'); TSP_Ledger.md rows 404-424, 471, 526; founder-vision/vision.jsonl FV-008; art-bible.md sections 1, 3, 4; art-doctrine.md; art-gate.py; no convening file exists for this build.
Spine and rulings checked: Spine: read a delivery, not just a transcript, and score only choices a speaker can change. Shot test: the scene shows a speaker at a lectern, sound arcs reaching rows of listeners and a transcript sheet, which is the title made visible and agrees with the closing slab about the room; it sets up the first delivery honestly. Material law: art-gate.py passed this file at a10fba0^ and HALTs it now (unprovenanced inline scene SVG, no data-art-class="studio-cut", no teaspoon/SSG provenance in the aria-label), which contradicts the founder art rulings of 2026-08-01 and the 2026-08-27 amendment and art-doctrine.md. FV-008 ("Must have >50% images") is still not met: the scene is a 240-300px band on a phone and a 34% column inside a 760-900px wrap on a desktop.
Notes for the builder: Keep the room, the listeners and the transcript sheet. One fix: mark the scene data-art-class="studio-cut" with SSG/teaspoon provenance in its aria-label and clear art-gate.py and art-execution-gate.py. While in there: the spotlight cone leans toward 'performance', which the closing slab says the rubric is not, so consider dropping it; the sound arcs still paint with --brass-fill inline (not --sc-); the transcript sheet, the object the player actually handles, sits half under the plate on a phone, so move it up into the visible band.
Verdict: HALT - spine is sound (the speaker and the room are the title), but the unprovenanced inline scene SVG fails art-gate.py, contradicting the founder art law; clears with the lane mark below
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

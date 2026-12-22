# BUILD CARD: the-tell.html
CHANGE: Closing a call (Not yet, Back to the piece) returns the reader to where they were in the piece; the board's row (Read it the other way, See your reads) docks at the bottom. No wording changed.

## DIRECTOR
Seats: Rhetorical Situation Director (brief), Creative Director (spine, HALT); Shot Director not seated (no image changed)
Who sees this screen: a workshop student tagging a piece spot by spot, who has just made or backed out of a call.
What the change must do: put them back at the spot they left, so the next tagged spot is still under the thumb, and keep the board row in reach.
Studio pieces reused: the game's own openCall and nextSpot handlers (the-tell.html:468-472, cancel and nextSpot listeners); founder-canon.md (Drafty vocabulary live in the-tell.html, CANON IN PRACTICE); TSP_Ledger.md mentions.
Spine and rulings checked: somebody read this before you: call the move, then flip to see the last reader's call. Returning to the spot keeps the chain of reads. Drafty vocabulary untouched. No conflict.
Target feeling: fellowship (an async reader before you) and discovery.
Freedom protected: interpretation: Not yet still lets the reader back out without committing.
Heuristic sweep: none fail from this change. Review run still HALTs on IMAGE_FLOOR (21% image), pre-existing and outside this batch. Rest n/a.
Evidence: reports/senses/the-tell/run.log @80f55444 (P1 HALTs; IMAGE_FLOOR); reports/senses/review-the-tell/run.log @f448226 (P1 clear, 4/4, md5 cf064ab2 matches build; IMAGE_FLOOR only); the-tell.html:220-221, :468.
Bet and test: If a closed call returns the reader to their spot, then they tag the next spot without scrolling back; it is wrong if a playtest shows players lost in the piece after a flip, or the docked row covering a call's Commit button.
Notes for the builder: the dock is #board > .controls only; keep it so the call's own controls do not dock. Do not fold the IMAGE_FLOOR fix into this batch.
Verdict: PASS (fix only; P1 cleared on the exact bytes)
SIGNED Director: director-helper-fixbatch-1222 (subagent), not the builder, 2026-12-22

## PRODUCER
Seat: Project Manager in the producer chair (SCOPE HALT)
Ships md5: cf064ab2
Replaces: play lane root the-tell.html (md5 04a3de34, the copy the Dec 17 senses run checked).
Scope held: yes. Fix batch item from the Dec 17 run; layout or sound fix only, no wording or design change. Senses re-run on these exact bytes (review copy) passed the finding this fixes.
Ledger: FUNES-LEDGER.md row 2026-12-22 fix batch.
Next action: Matt plays it on his phone; a full re-check of all 44 games only on his yes.
Founder question: none for this file.
Verdict: PASS
SIGNED Producer: fix-batch thread session, 2026-12-22

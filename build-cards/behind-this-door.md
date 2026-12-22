# BUILD CARD: behind-this-door.html
CHANGE: Layout only: the two Knock start buttons on the title and the Next door / Swing the door again pair after a reveal dock at the bottom of the screen. No wording changed.

## DIRECTOR
Seats: Rhetorical Situation Director (brief), Creative Director (spine, HALT); Shot Director not seated (no image changed)
Who sees this screen: a player at the title choosing a set of doors, then a player who has just seen what is behind a door.
What the change must do: keep the next knock and the next door one thumb away, so the rhythm of knock, reveal, next stays unbroken.
Studio pieces reused: the game's own .stack blocks (behind-this-door.html:209-210 dock rule, direct children of #title and #revealBlock); founder grep: TSP_Ledger.md (3 mentions, pre-existing contrast HALT noted, no ruling against this).
Spine and rulings checked: a door, a knock, a writer revealed, the next door. The dock serves the rhythm. No founder ruling conflicts.
Target feeling: discovery: the reveal stays the reward and the next door stays close.
Freedom protected: experiment: both start sets and 'Swing the door again' stay equal choices.
Heuristic sweep: none fail from this change. Pre-existing contrast HALT (TSP_Ledger.md) untouched. Rest n/a.
Evidence: reports/senses/behind-this-door/run.log @80f55444 (P2 HALTs: Knock: World Doors, Next door); reports/senses/review-behind-this-door/run.log @f448226 (PASS, 3/3); behind-this-door.html:209-210.
Bet and test: If the start and next pairs dock, then a phone player knocks through doors without scrolling; it is wrong if a playtest shows the dock covering the reveal text or the keyring.
Notes for the builder: keep the paper background on the dock so text does not show through; no other change.
Verdict: PASS (layout-only fix; review run clears both P2 HALTs)
SIGNED Director: director-helper-fixbatch-1222 (subagent), not the builder, 2026-12-22

## PRODUCER
Seat: Project Manager in the producer chair (SCOPE HALT)
Ships md5: 16afa745
Replaces: play lane root behind-this-door.html (md5 561aee89, the copy the Dec 17 senses run checked).
Scope held: yes. Fix batch item from the Dec 17 run; layout or sound fix only, no wording or design change. Senses re-run on these exact bytes (review copy) passed the finding this fixes.
Ledger: FUNES-LEDGER.md row 2026-12-22 fix batch.
Next action: Matt plays it on his phone; a full re-check of all 44 games only on his yes.
Founder question: none for this file.
Verdict: PASS
SIGNED Producer: fix-batch thread session, 2026-12-22

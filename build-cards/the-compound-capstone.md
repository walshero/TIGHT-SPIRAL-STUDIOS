# BUILD CARD: the-compound-capstone.html
CHANGE: Layout only: on a long page each station's forward button (Set out, Next station, Last station, Why a paper should work this way) sticks to the bottom of the screen so a thumb reaches it without a scroll. No wording changed.

## DIRECTOR
Seats: Rhetorical Situation Director (brief), Creative Director (spine, HALT); Shot Director not seated (no image changed)
Who sees this screen: a student riding the paper station by station on a phone, carrying the last station's thinking and wanting the next one.
What the change must do: keep the next station one thumb away at the end of a long station, without covering the reading or changing the route.
Studio pieces reused: the game's own .go[data-to] buttons (the-compound-capstone.html:227-228 dock rule); Dec 17 senses bundle; founder grep: TSP_Ledger.md has one sweep mention, no ruling on this file.
Spine and rulings checked: a paper you ride: thinking moves station to station ('How does thinking move?'). The dock serves the ride. No founder ruling conflicts.
Target feeling: narrative and discovery: forward motion through the paper stays felt, not hunted for.
Freedom protected: effort and interpretation: the station text is unchanged and the reader still chooses when to go on.
Heuristic sweep: none fail. H4 now passes (forward control in view); A3 unchanged. Rest n/a (CSS only).
Evidence: reports/senses/the-compound-capstone/run.log @80f55444 (4 P2 HALTs: Set out, Next station x2, Why a paper); reports/senses/review-the-compound-capstone/run.log @f448226 (PASS, 10/10); the-compound-capstone.html:227-228.
Bet and test: If the forward button rides the bottom, then a phone player moves station to station without scrolling to find it; it is wrong if a playtest shows the docked button covering the last lines of a station or a player tapping it before reading.
Notes for the builder: keep it to the one rule. Selector is direct children only (.screen > .go[data-to]); keep it so no back or inner button docks.
Verdict: PASS (layout-only fix; review run clears all four P2 HALTs)
SIGNED Director: director-helper-fixbatch-1222 (subagent), not the builder, 2026-12-22

## PRODUCER
Seat: Project Manager in the producer chair (SCOPE HALT)
Ships md5: abc82435
Replaces: play lane root the-compound-capstone.html (md5 fe0d0298, the copy the Dec 17 senses run checked).
Scope held: yes. Fix batch item from the Dec 17 run; layout or sound fix only, no wording or design change. Senses re-run on these exact bytes (review copy) passed the finding this fixes.
Ledger: FUNES-LEDGER.md row 2026-12-22 fix batch.
Next action: Matt plays it on his phone; a full re-check of all 44 games only on his yes.
Founder question: none for this file.
Verdict: PASS
SIGNED Producer: fix-batch thread session, 2026-12-22

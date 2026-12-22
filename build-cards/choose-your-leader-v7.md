# BUILD CARD: choose-your-leader-v7.html
CHANGE: v7.1 to v7.2 (title and META): 'The room goes quiet. Listen.' sticks to the bottom; each Not much / Some / Mostly / Fully trust question becomes a panel docked at the bottom, a 2x2 grid on phones. No wording changed.

## DIRECTOR
Seats: Rhetorical Situation Director (brief), Creative Director (spine, HALT); Shot Director not seated (no image changed)
Who sees this screen: an EN195 student or playtester who has just read a notice (or seen the frame) and must now say how much they trust the speaker.
What the change must do: put Listen and the four trust answers under the thumb at the moment of judgment, as equals, without changing the question or the order of the scene.
Studio pieces reused: build-cards/choose-your-leader-v7.md (v7.1 card, 2026-12-19); the game's own .trust groups (choose-your-leader-v7.html:186, :205) and dock rules (:133-141); founder rulings FV-265, FV-042, TSP_Ledger.md 2026-08-10 ship entry.
Spine and rulings checked: FV-265 'the choices your leader makes and how they impact your life', felt through what you saw before you trust. The dock keeps that order (v7.1 [hidden] rule still wins with !important). No conflict.
Target feeling: narrative and challenge: the trust call is the beat; making all four answers equally reachable keeps it a real choice.
Freedom protected: interpretation: four answers stay equal in a 2x2 grid; none is nearer the thumb than another.
Heuristic sweep: H4 at risk: the docked .trust panel (z-index 30, full width on phones) can sit over the fixed Home/Comfort corner (.corner z-index 9, choose-your-leader-v7.html:271). Rest none fail; A3 improves.
Evidence: reports/senses/choose-your-leader-v7/run.log @80f55444 (P2 HALTs: Listen, Not much, Some); reports/senses/review-choose-your-leader-v7/run.log @f448226 (PASS, 8/8, md5 abeae703 matches build); choose-your-leader-v7.html:133-141, :271.
Bet and test: If Listen and the trust panel dock at the bottom, then a phone player answers the trust question without scrolling and spreads answers across all four; it is wrong if a playtest shows answers bunching on one cell, or Home/Comfort unreachable while the panel is docked.
Notes for the builder: raise .corner above the dock (z-index > 30) or keep the dock clear of it, then check a phone at 390 px with a trust question showing. Keep the v7.1 [hidden] rule untouched.
Verdict: PASS (fix only, order of the scene kept; corner overlap must be cleared before producer)
SIGNED Director: director-helper-fixbatch-1222 (subagent), not the builder, 2026-12-22

## PRODUCER
Seat: Project Manager in the producer chair (SCOPE HALT)
Ships md5: 7c91cd3a
Replaces: play lane root choose-your-leader-v7.html (md5 64e48a5b, the copy the Dec 17 senses run checked).
Scope held: yes. Fix batch item from the Dec 17 run; layout or sound fix only, no wording or design change. Senses re-run on these exact bytes (review copy) passed the finding this fixes.
Ledger: FUNES-LEDGER.md row 2026-12-22 fix batch.
Next action: Matt plays it on his phone; a full re-check of all 44 games only on his yes.
Founder question: none for this file.
Verdict: PASS
SIGNED Producer: fix-batch thread session, 2026-12-22

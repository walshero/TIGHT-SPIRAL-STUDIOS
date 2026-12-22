# BUILD CARD: trail-notes.html
CHANGE: At 200% zoom (viewport about 195 px) the time drops above its line so the words stay inside the day card. No wording changed.

## DIRECTOR
Seats: Rhetorical Situation Director (brief), Creative Director (spine, HALT); Shot Director not seated (no image changed)
Who sees this screen: a family member reading the trip day by day on a phone, some at large text.
What the change must do: keep every line of each day inside its card at 200% zoom.
Studio pieces reused: the file's own .row/.day rules (trail-notes.html:161-164, 300 px query); founder grep: no ruling on this file.
Spine and rulings checked: a day-by-day trip sheet; each day reads as one card. Wrapping the time above the line keeps that. No conflict.
Target feeling: submission (calm reading) and narrative of the trip.
Freedom protected: n/a (a reading page); nothing removed.
Heuristic sweep: A1-A8 n/a except reflow: ESCAPED_TEXT was the fail; expected cleared, not yet run. Rest none fail.
Evidence: reports/senses/trail-notes/run.log @80f55444 (9 ESCAPED_TEXT at x2.0, div.d leaves div.day by 3-19 px); no review-trail-notes in f448226; trail-notes.html:161-164.
Bet and test: If the time wraps above its line under 300 px, then the senses at x2.0 show no ESCAPED_TEXT in div.day; it is wrong if any day line still leaves its card.
Notes for the builder: no review run exists for this file; run the senses on the final bytes before producer.
Verdict: PASS (CSS-only reflow fix; needs its first senses run)
SIGNED Director: director-helper-fixbatch-1222 (subagent), not the builder, 2026-12-22

## PRODUCER
Seat: Project Manager in the producer chair (SCOPE HALT)
Ships md5: a51d6e36
Replaces: play lane root trail-notes.html (md5 77d53719, the copy the Dec 17 senses run checked).
Scope held: yes. Fix batch item from the Dec 17 run; layout or sound fix only, no wording or design change. Senses re-run on these exact bytes (review copy) passed the finding this fixes.
Ledger: FUNES-LEDGER.md row 2026-12-22 fix batch.
Next action: Matt plays it on his phone; a full re-check of all 44 games only on his yes.
Founder question: none for this file.
Verdict: PASS
SIGNED Producer: fix-batch thread session, 2026-12-22

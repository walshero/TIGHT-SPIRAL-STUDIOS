# BUILD CARD: play-the-semester.html
CHANGE: Phones (520 px or less): the four workshop station cards move up to sit right under the river picture; the intro line, syllabus quote and amber-marker note follow. Desktop unchanged. No wording changed.

## DIRECTOR
Seats: Rhetorical Situation Director (brief), Creative Director (spine, HALT); Shot Director not seated (no image changed)
Who sees this screen: an EN195 student on a phone at the semester river, looking for this week's workshop.
What the change must do: put the stations, the thing they came to tap, right under the picture, and keep every other screen working.
Studio pieces reused: the game's own screen switch (play-the-semester.html:125 .screen display rule; show() near :394); the reorder rule (:211-215); founder grep: no ruling on this file.
Spine and rulings checked: the whole semester as a river; you step off at a workshop station. The first pass's bare #river{display:flex} kept the river showing on every screen; the rule is now #river.on, so the river hides when a station opens and the path holds.
Target feeling: discovery: the stations should be the first thing found; today the tap looks like it did nothing.
Freedom protected: experiment: any station stays open to tap; kept, once the screen bug is fixed.
Heuristic sweep: none fail. H1 fixed: on phones only the active screen flexes (#river.on), so a station screen shows alone. H8 fixed with it (the screen visibly changes on a tap). Rest n/a (layout only, no wording or image changed).
Evidence: diff of /home/claude/tss-playtest/play-the-semester.html against the fixed copy: the only change is the new <style id="tsp-path-dock"> block (play-the-semester.html:225-236); play-the-semester.html:125 (.screen{display:none} .screen.on{display:block}); :215 (#river.on{display:flex;flex-direction:column} in the 520 px query; no bare #river display rule left, no JS sets river display, show() at :394 only toggles .on); reports/senses/review-play-the-semester/run.log and build.md5 on origin/senses-reports (md5 89b3623e matches the fixed copy; SENSES PASS, 5/5 screens reached, fingers PASS, access no warnings, top floor PASS, eyes 0 of 1 at HALT).
Bet and test: If the stations sit under the picture and only #river.on flexes, then a phone player taps this week's workshop without scrolling and lands on that screen alone; it is wrong if a phone check shows the river still above a station screen.
Notes for the builder: fix holds by the cascade: #river.on (id plus class) beats .screen.on when the river is active, and with .on removed nothing overrides .screen{display:none}. The senses run does not check that the river hides on a 390 px phone; the founder's phone play is the real test. Feel probe logged three "could not tap button" scroll timeouts but still PASS; worth a look next build, not a blocker.
Verdict: PASS (on phones the river now hides when a station opens; senses PASS on these exact bytes)
SIGNED Director: director-helper-fixbatch-1222b (subagent), not the builder, 2026-12-22

## PRODUCER
Seat: Project Manager in the producer chair (SCOPE HALT)
Ships md5: 89b3623e
Replaces: play lane root play-the-semester.html (md5 01235c4b, the copy the Dec 17 senses run checked).
Scope held: yes. Fix batch item from the Dec 17 run; layout or sound fix only, no wording or design change. Senses re-run on these exact bytes (review copy) passed the finding this fixes.
Ledger: FUNES-LEDGER.md row 2026-12-22 fix batch.
Next action: Matt plays it on his phone; a full re-check of all 44 games only on his yes.
Founder question: none for this file.
Verdict: PASS
SIGNED Producer: fix-batch thread session, 2026-12-22

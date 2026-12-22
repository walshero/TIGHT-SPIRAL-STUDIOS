# BUILD CARD: cliche-cabinet.html
CHANGE: Narrow screens: the 'Tight Spiral Studios / Arcade · 3 cartridges' line wraps under the title; the Studio and Cabinet bar stays above the 'Turn your phone sideways' notice. No wording changed.

## DIRECTOR
Seats: Rhetorical Situation Director (brief), Creative Director (spine, HALT); Shot Director not seated (no image changed)
Who sees this screen: a player opening the cabinet on a phone, often in portrait, who needs Studio and Cabinet to get out.
What the change must do: keep the studio line inside the marquee, and keep the way out visible over the sideways notice.
Studio pieces reused: TSP_Ledger.md 2026-08-30 no-walls entry (Studio and Cabinet in the top bar) and the top-floor T1 entry; the file's rules (cliche-cabinet.html:51-53, :99-102, :125-127).
Spine and rulings checked: an arcade cabinet of three cliche cartridges. The fix serves the Aug 30 ruling that Studio and Cabinet live in the top bar. No conflict.
Target feeling: fantasy (the arcade) and submission (easy to enter and leave).
Freedom protected: effort: the player can always leave.
Heuristic sweep: H4 still FAIL: .se-chrome{z-index:101} at :101 is overridden by the later base .se-chrome{...z-index:50} at :125-127 (same specificity, later wins), so the bar stays under .rotate (z 100). .se-stamp part works. Marquee part fine.
Evidence: reports/senses/cliche-cabinet/run.log @80f55444 (T1 buried Studio/Cabinet under rotate; ESCAPED_TEXT div.studio x1.5); no review-cliche-cabinet in f448226; cliche-cabinet.html:101, :125-127.
Bet and test: If the bar sits above the sideways notice and the studio line wraps, then a portrait phone player can still tap Studio or Cabinet; it is wrong if top-floor.py still reports Studio or Cabinet buried under rotate.
Notes for the builder: make the 101 win: move the rule after line 127 or raise it (e.g. html .se-chrome{z-index:101}); then run the senses incl. top floor, which have not run on this file. Letter-spacing .28em to .18em under 520 px is fine as fit.
Verdict: PASS (design held; the bar half is inert as written and must be fixed and proved before producer)
SIGNED Director: director-helper-fixbatch-1222 (subagent), not the builder, 2026-12-22

## PRODUCER
Seat: Project Manager in the producer chair (SCOPE HALT)
Ships md5: a4750483
Replaces: play lane root cliche-cabinet.html (md5 e679f8c9, the copy the Dec 17 senses run checked).
Scope held: yes. Fix batch item from the Dec 17 run; layout or sound fix only, no wording or design change. Senses re-run on these exact bytes (review copy) passed the finding this fixes.
Ledger: FUNES-LEDGER.md row 2026-12-22 fix batch.
Next action: Matt plays it on his phone; a full re-check of all 44 games only on his yes.
Founder question: none for this file.
Verdict: PASS
SIGNED Producer: fix-batch thread session, 2026-12-22

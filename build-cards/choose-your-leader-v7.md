# BUILD CARD: choose-your-leader-v7.html
CHANGE: v7.1, one CSS line: [hidden]{display:none!important}, so the Listen and Back-to-the-set buttons stay hidden until the player taps a notice and walks the house (Dec 17 check G3; founder 2026-12-19 "Fix v7"). Title and banner say v7.1.

## DIRECTOR
Seats: Rhetorical Situation Director (brief), Creative Director (spine, HALT); Shot Director not seated (no image changed)
Who sees this screen: a player (EN195 student or playtester) on any of the six scenes, carrying in only the notice they are about to tap; before the fix they also saw Listen and Back to the set at once, so they could jump the notice and the walk.
What the change must do: restore the intended order on every scene: tap a notice, then Listen; walk the house, then Back to the set. Nothing else about the screen may change.
Studio pieces reused: the game file's own toggles (choose-your-leader-v7.html:451-457, :532, :580-584); goal route studio-senses/goal-routes/choose-your-leader-v7.json; founder rulings via grep of TSP_Ledger.md (2026-08-10 v7 ship entry) and founder-vision/vision.jsonl (FV-265, FV-042).
Spine and rulings checked: spine is FV-265 "the choices your leader makes and how they impact your life", felt through what you were allowed to see before you trust. Gating the address behind the notice serves that spine; no ruling conflicts. Founder ordered this fix today ("Fix v7").
Target feeling: narrative and discovery: the player reads what the record shows before hearing the speech, and walks the house to find the cost.
Freedom protected: interpretation and effort: the player still chooses which notice and whether to trust; only the skip is closed.
Heuristic sweep: none fail. H5 (skip content) is not breached: the notice and walk are the play itself, not non-playable content. H1 now passes (buttons appear in response to actions). Rest n/a (CSS-only, no copy, image, timer or input change).
Evidence: choose-your-leader-v7.html:101 (the rule); :161-162, :228-229, :256 (the only elements carrying hidden: noticeOut, toAddress, walkOut, walkDone, engine; all toggled only through the .hidden property, plus roomPlate at :433-438); /home/claude/build/skip.js run by director: before = toAddress and walkDone hidden true / display block; after = hidden true / display none, and toAddress shows (block) after a notice chip.
Bet and test: If the [hidden] rule holds, then a player on each scene sees Listen only after tapping a notice and Back to the set only after the walk; it is wrong if the goal-route run or a playtest shows either button before its step, or a player stuck with no way forward after tapping a notice or finishing the walk.
Notes for the builder: keep it to this one rule plus the v7.1 label; rerun the goal route through all six scenes before promoting, since the old route may have tapped the early buttons.
Verdict: PASS (one-line fix the founder asked for; restores the designed order; no element relies on showing while hidden)
SIGNED Director: director-helper-3 (subagent), not the builder, 2026-12-19

## PRODUCER
Seat: Project Manager in the producer chair (SCOPE HALT)
Ships md5: 64e48a5b
Replaces: play lane root choose-your-leader-v7.html (v7.0, live since 2026-08).
Scope held: yes. One CSS rule plus the version in title and banner; nothing else touched.
Ledger: FUNES-LEDGER.md row added in the same push.
Next action: Matt plays scene 1 on his phone and confirms Listen appears only after a notice.
Founder question: none.
Evidence: jsdom skip.js (buttons hidden until the notice and the walk); goal routes shift and arc finish with every tapped button visible at tap time (/home/claude/build/route.js). BLIND here: comfort-gate, player-clear, render ticks (no Chromium); cloud-browser look instead.
Verdict: PASS
SIGNED Producer: CYL thread session (builder), 2026-12-19

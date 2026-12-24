# BUILD CARD: literature-web.html
CHANGE: v0.2 redraws the first screen as a Visual Thesaurus style word web: plain words on thin lines, small colored dots where the lines branch, the picked book large in the middle. The paper-cut jacket and the reasons move to a second layer below it.

## DIRECTOR
Seats: Rhetorical Situation Director (brief), Creative Director (spine, HALT), Shot Director (first screen redrawn)
Who sees this screen: Matt first, on a phone, with retinitis pigmentosa, comparing it from memory with the Visual Thesaurus he named. After him, students and colleagues who may know three of these titles.
What the change must do: make Matt see the Visual Thesaurus web before he reads a word, then pick a word and watch the web re-form around it.
Studio pieces reused: webs/engine/web.js (ranking, Back, Find, modes), the paper-cut jacket, emblems and scene from v0.1, the lab header with version and LAB chips, and the three-mode button.
Spine and rulings checked: Matt's 2026-12-24 words on the first layer are the source, and they outrank paper cut on that layer only; paper cut keeps the second. Held: no walls, three modes on one icon button, no empty top, version on the surface; the plain dots are branch points, not stand-ins for things. Weak: the v0.1 spine, that every string has a reason you can read, is out of sight on a phone, because a pick leaves only a count under the web.
Target feeling: discovery, because the reward is the next word you did not expect. The web should feel loose and alive, not like a diagram.
Freedom protected: wandering: any word or dot can be picked, Back names where it goes, and nothing is scored.
Heuristic sweep: judged on five pictures, all in Light. No outright failure. At risk: H4 (words cover each other and lose letters mid-glide), H8 (the solid navy Show others button is louder than the web), A1 (18px words on a phone), A2 (Grief and Mothers share one red and nothing says what a color means), A5 (the glide overshoots and pushes words off both sides). Dark, Sharp and a short phone screen were not seen.
Evidence: /tmp/look/visual-thesaurus-real.png, phone500.png, laptop.png, phone-after-pick.png, glide-frames.png and second-layer.png; webs/engine/wordweb.js:1-129; webs/engine/web.js:61-92 and :129-136; webs/engine/web.css (18px words, 24px dots, day line #77706a at 4.7 to 1 on the field, computed). Pictures and source only; I did not run the page.
Bet and test: If the first layer is plain words, thin lines and dots around one large word, then Matt will call it the Visual Thesaurus look unprompted and pick at least three words in a row; it is wrong if he asks for the first layer again, or stops after one pick because he cannot tell why two books are tied.
Notes for the builder: (1) Clean the glide: no overshoot past the screen edge, and no word box covering another word or dot; fade the kept words while they cross, or move them on paths that clear. (2) On a phone set the words at 20px and let the lowest-ranked words go to make room. (3) After a pick, replace the count with the reason, such as "From Beloved, by Ghosts:" and the phrase already in the data. (4) Make Show others an outline button like its neighbors and call it More books. (5) Cut the second layer's scene to about half its height so the first sentence and the reasons come up sooner; the second layer earns its place through the reasons, not the trees. Before the link goes out, look at Dark and Sharp, and at 390x664 with the Back row showing.
Verdict: PASS (the still first screen reads as the Visual Thesaurus at a glance, in Light; note 1 should be fixed before Matt sees it, and Dark and Sharp still need a look)
SIGNED Director: director-helper-wordweb-1224 (subagent), not the builder, 2026-12-24

## PRODUCER
Seat: Project Manager in the producer chair (SCOPE HALT)
Ships md5: e8ad1f47
Replaces: v0.1 (c6934a10) at lab/literature-web.html on the play lane. Same data, same links, same address.
Scope held: yes. First layer redrawn after Matt's note, jackets and reasons moved to a second layer, data untouched. All five director notes done before he sees it: no overshoot and kept words fade while they cross, 20px phone words, the reason shown after a pick, an outline "More books" button, a scene half as tall. Dark, Sharp and 390x664 looked at.
Ledger: FUNES-LEDGER.md row written 2026-12-24.
Next action: Matt opens it and says whether this is the web he meant; then the EN195 objectives web takes webs/engine/wordweb.js.
Founder question: none
Verdict: PASS
SIGNED Producer: litweb-build-session, 2026-12-24

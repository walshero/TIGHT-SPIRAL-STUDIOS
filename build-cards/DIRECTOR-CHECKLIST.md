# Director checklist (card v2, from 2026-12-17)

Added 2026-12-17 after a research pass on how studios and researchers review games
(Matt, 2026-12-17: "researching game design pipelines and skills and working to improve
my studio agentic play testing and design capabilities"). The first director pass
(2026-12-15) halted 9 of 10 panels on judgment alone. This checklist makes every
verdict cite what it looked at, so a PASS can be checked and a HALT can be argued with.

The fresh helper reads this file with `README.md`. Five lines join the DIRECTOR section.
`build-card-gate.py` requires them on any card signed 2026-12-17 or later.

## The five new lines

1. `Target feeling:` one or two of the eight MDA aesthetics, and why this screen serves
   them: sensation, fantasy, narrative, challenge, fellowship, discovery, expression,
   submission. Reason from what the player feels down to the mechanic, never the reverse.
   (Hunicke, LeBlanc, Zubek, "MDA: A Formal Approach to Game Design",
   https://users.cs.northwestern.edu/~hunicke/MDA.pdf)
2. `Freedom protected:` which freedom of play this moment keeps open: to fail, to
   experiment, to fashion an identity, of effort, of interpretation. A learning game that
   closes all of them is a quiz with art. (Klopfer, Osterweil, Salen 2009, "Moving
   Learning Games Forward", MIT Education Arcade,
   https://education.mit.edu/wp-content/uploads/2018/10/MovingLearningGamesForward_EdArcade.pdf)
3. `Heuristic sweep:` the codes below that FAIL, each with a few words, or `none fail`.
   Codes the change cannot touch may be skipped; say `rest n/a`.
4. `Evidence:` the paths the verdict rests on: a senses bundle
   (`reports/senses/<stem>/sighted.md`, `ear.md`, `run.log`), a cloud-browser screenshot,
   a line in the game file (`file.html:1234`). The gate wants at least one path.
5. `Bet and test:` the design as a hypothesis: "If <change>, then <player does X>; it is
   wrong if <what a playtest or the senses would show>." (Ambinder, Valve, GDC 2009,
   https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf)

Candor is the rule: notes are on the build, never the builder, and the director advises;
the founder decides (Catmull 2014, https://www.fastcompany.com/3027135/inside-the-pixar-braintrust).

## Heuristic codes

### H: game usability (Pinelle, Wong, Stach, CHI 2008, verbatim)
Source: https://course.ccs.neu.edu/is4300f15/ssl/pinelle-chi08.pdf
- H1 Provide consistent responses to the user's actions.
- H2 Allow users to customize video and audio settings, difficulty and game speed.
- H3 Provide predictable and reasonable behavior for computer controlled units.
- H4 Provide unobstructed views that are appropriate for the user's current actions.
- H5 Allow users to skip non-playable and frequently repeated content.
- H6 Provide intuitive and customizable input mappings.
- H7 Provide controls that are easy to manage, and that have an appropriate level of sensitivity and responsiveness.
- H8 Provide users with information on game status.
- H9 Provide instructions, training, and help.
- H10 Provide visual representations that are easy to interpret and that minimize the need for micromanagement.

### A: access (Game Accessibility Guidelines basic tier, WCAG 2.2, AbleGamers APX)
Sources: https://gameaccessibilityguidelines.com/full-list/ ,
https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/ ,
https://accessible.games/accessible-player-experiences/access-patterns/
- A1 Text and controls contrast with what is behind them (studio-eyes checks this).
- A2 No information carried by colour alone (look at the screen in grayscale).
- A3 Controls large and well spaced on a phone (founder floor 44 px; fingers checks).
- A4 Every drag has a single-tap way to do the same thing (WCAG 2.2, 2.5.7).
- A5 Motion that is not the point stops when the player asks for reduced motion (WCAG 2.3.3; access-probe checks).
- A6 The screen reader hears what the eye sees (ear.md from personas.py).
- A7 Play starts without a wall of menus or reading (GAG basic; the studio's opening-wall rule).
- A8 A slow player is never punished by a clock (APX "Slow It Down"; XAG 116).
- A9 Nothing flashes more than three times a second over a large part of the screen (WCAG 2.3.1, XAG 118; access-probe warns, 2026-12-23).
- A2 is also screened by access-probe (2026-12-23): sibling shapes told apart only by a red-green difference. T: text-spacing override cuts words (WCAG 1.4.12).
- S  Safari: the iPhone engine shows the same first screen, throws no new script error, and the first tap answers (safari-probe warns, 2026-12-23; WebKit on Linux, not an iPhone).

### L: learning (evidence-centered design, lite)
Sources: Mislevy, Almond, Lukas 2003, ETS RR-03-16,
https://www.ets.org/research/policy_research_reports/publications/report/2003/hsgs.html ;
Shute and Rahimi, https://myweb.fsu.edu/vshute/pdf/saecdpreprint.pdf
- L1 The skill the game names is the skill the taps practice (Horvath's seat owns this).
- L2 Each task makes the player do something that shows the skill, and the game can see it.
- L3 Failing teaches: a wrong move shows why, and costs little (freedom to fail).

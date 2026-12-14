# Studio Senses: play-lane run

44 builds. 4 pass all senses.

| Build | Verdict | Blocking findings | By sense |
|---|---|---|---|
| xenos-mail-drop | HALT | 20 | ears 2, eyes 14, top floor 4 |
| fys_fys-treasure-trove | HALT | 11 | eyes 11 |
| xenos-triangulate | HALT | 9 | eyes 6, top floor 3 |
| cliche-city | HALT | 5 | eyes 2, fingers play 1, top floor 2 |
| xenos-loteria | HALT | 5 | ears 1, eyes 4 |
| choose-your-leader-v7 | HALT | 4 | fingers play 4 |
| cliche-hunter | HALT | 4 | eyes 2, fingers play 2 |
| found | HALT | 4 | eyes 2, fingers play 2 |
| the-compound-capstone | HALT | 4 | fingers play 4 |
| cliche-field | HALT | 3 | fingers play 1, top floor 2 |
| cliche-line | HALT | 3 | fingers play 1, top floor 2 |
| kireji-pond | HALT | 3 | feel 3 |
| the-console | HALT | 3 | feedback floor 3 |
| the-tell | HALT | 3 | fingers play 3 |
| behind-this-door | HALT | 2 | fingers play 2 |
| cliche-cabinet | HALT | 2 | top floor 2 |
| mail-drop | HALT | 2 | eyes 2 |
| play-the-semester | HALT | 2 | fingers play 2 |
| play-the-semester-flash | HALT | 2 | fingers play 2 |
| whose-draft | HALT | 2 | eyes 2 |
| flash-ballast | HALT | 1 | fingers play 1 |
| reading-the-fireground | HALT | 1 | eyes 1 |
| table-four | HALT | 1 | eyes 1 |
| ai-resilient-assignment | HALT | 0 | none |
| cliche-cowpaths | HALT | 0 | none |
| close-the-loop | HALT | 0 | none |
| course-river | HALT | 0 | none |
| dad-energy | HALT | 0 | none |
| funny-boneys-factory | PASS | 0 | none |
| how-an-idea-travels | HALT | 0 | none |
| reading-lamp | HALT | 0 | none |
| real-cost | HALT | 0 | none |
| row-k-dress-rehearsal | HALT | 0 | none |
| sandbags | HALT | 0 | none |
| score-the-room | HALT | 0 | none |
| sticker-price | PASS | 0 | none |
| the-asking-room | PASS | 0 | none |
| the-viscosity | HALT | 0 | none |
| trail-notes | HALT | 0 | none |
| update-the-model | HALT | 0 | none |
| who-holds-the-room | HALT | 0 | none |
| workshop-wall | HALT | 0 | none |
| writerly-moves-deck | HALT | 0 | none |
| your-rp-world | PASS | 0 | none |

## First blocking line per sense

### xenos-mail-drop
- **ears:** HALT  E2 MUTE WORKS  no sound control found. [CITED] WCAG 2.2 SC 1.4.2.
- **top floor:** HALT T1 iphone: 6 buried text: sign "MAIL DROP" under panel; stat "Level 1" under panel
- **eyes:** CONTRAST [default] li.empty "Your inbox is empty. Mor" = 1.2:1 (floor 4.5, ground div.box)

### fys_fys-treasure-trove
- **eyes:** NONTEXT [default] circle in "svg" = 1.4:1 against what it sits on (floor 3.0, SC 1.4.11). A line or a dot that

### xenos-triangulate
- **top floor:** HALT T1 iphone: 7 buried text: H1 "Triangulate" under panel; stat "Time 10:00" under panel
- **eyes:** CONTRAST [default] p "Clear the board by match" = 3.7:1 on IMAGE/GRADIENT (floor 4.5)

### cliche-city
- **fingers play:** HALT  P3 shallow: never reached overScreen
- **top floor:** HALT T1 iphone: 10 buried text: se-version "· v16 75e938c" under tsp-rot; SPAN "75e938c" under tsp-rot
- **eyes:** OBSCURED [default] header covers 60% of a line of "Each slab is one cliché; its" at the top of the page, where

### xenos-loteria
- **ears:** HALT  E3 MUTE REACHABLE  sound control not in view in state(s) [5, 6, 8, 10]. [CITED] WCAG 1.4.2.
- **eyes:** CONTRAST [default] p.credit "Pictures:" = 1.3:1 (floor 4.5, ground body)

### choose-your-leader-v7
- **fingers play:** HALT  P2 path in view: 'The room goes quiet. Listen.' (s-room -> s-address) needed a scroll

### cliche-hunter
- **fingers play:** HALT  P2 path in view: 'Take the impression' (s-set -> s-print) needed a scroll
- **eyes:** CONTRAST [default] h1 "Cliché Hunter" = 1.0:1 on IMAGE/GRADIENT (floor 3.0)

### found
- **fingers play:** HALT  P2 path in view: 'Take these three to the table' (s-shelf -> s-table) needed a scroll
- **eyes:** CONTRAST [default] h1 "Found" = 1.0:1 on IMAGE/GRADIENT (floor 3.0)

### the-compound-capstone
- **fingers play:** HALT  P2 path in view: 'Set out →' (compound -> st1) needed a scroll

### cliche-field
- **fingers play:** HALT  P3 shallow: never reached winScreen, overScreen
- **top floor:** HALT T1 iphone: 1 buried text: SPAN "75e938c" under rk

### cliche-line
- **fingers play:** HALT  P3 shallow: never reached waveScreen, overScreen
- **top floor:** HALT T1 iphone: 7 buried text: hud-item "Cut0" under lede; hud-item gold "Line1" under tsp-rot

### kireji-pond
- **feel:** HALT F5 BROKEN_MOTION escaped the page: ellipse at 813,583

### the-console
- **feedback floor:** HALT F2 founder-iphone tap 1: no on-screen receipt for this tap (got 'Boost 1: you delivered Mom’s comment: “B

### the-tell
- **fingers play:** HALT  P1 verb in view: core verb 'A prior reader tagged this. Call the move: where it had hung' needed a scrol

### behind-this-door
- **fingers play:** HALT  P2 path in view: 'Knock: World Doors' (title -> round) needed a scroll

### cliche-cabinet
- **top floor:** HALT T1 iphone: 3 buried text: se-home "Studio" under rotate; se-home "Cabinet" under rotate

### mail-drop
- **eyes:** CONTRAST [default] h1 "Mail Drop" = 1.0:1 on IMAGE/GRADIENT (floor 3.0)

### play-the-semester
- **fingers play:** HALT  P2 path in view: 'WORKSHOP 3 · WEEKS 4–5The 10-Minute PlayTension on a small s' (river -> w3) needed a s

### play-the-semester-flash
- **fingers play:** HALT  P2 path in view: 'Open what fits →' (student -> unlock) needed a scroll

### whose-draft
- **eyes:** OBSCURED [default] focused button "STEP ONE

### flash-ballast
- **fingers play:** HALT  P2 path in view: 'Walk up to the balloon →' (scene -> play) needed a scroll

### reading-the-fireground
- **eyes:** OBSCURED [default] focused a "Skip to content" is more than half hidden under header (SC 2.4.11). Add scroll-p

### table-four
- **eyes:** OBSCURED [default] focused a "Skip to the room" is more than half hidden under header (SC 2.4.11). Add scroll-


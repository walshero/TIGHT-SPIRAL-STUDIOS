# Studio Senses: play-lane run

44 builds. 7 pass all senses.

| Build | Verdict | Blocking findings | By sense |
|---|---|---|---|
| cliche-city | HALT | 17 | eyes 14, fingers play 1, top floor 2 |
| cliche-field | HALT | 17 | eyes 14, fingers play 1, top floor 2 |
| cliche-line | HALT | 17 | eyes 14, fingers play 1, top floor 2 |
| ai-resilient-assignment | HALT | 14 | eyes 14 |
| fys_fys-treasure-trove | HALT | 14 | eyes 14 |
| row-k-dress-rehearsal | HALT | 11 | eyes 11 |
| dad-energy | HALT | 10 | eyes 10 |
| play-the-semester | HALT | 10 | eyes 8, fingers play 2 |
| close-the-loop | HALT | 9 | eyes 9 |
| reading-the-fireground | HALT | 9 | eyes 9 |
| trail-notes | HALT | 9 | eyes 9 |
| whose-draft | HALT | 9 | eyes 9 |
| kireji-pond | HALT | 8 | eyes 5, feel 3 |
| real-cost | HALT | 8 | eyes 8 |
| who-holds-the-room | HALT | 8 | eyes 8 |
| choose-your-leader-v7 | HALT | 7 | eyes 3, fingers play 4 |
| score-the-room | HALT | 7 | eyes 7 |
| cliche-hunter | HALT | 6 | eyes 4, fingers play 2 |
| found | HALT | 5 | eyes 3, fingers play 2 |
| the-tell | HALT | 5 | eyes 2, fingers play 3 |
| update-the-model | HALT | 5 | eyes 5 |
| workshop-wall | HALT | 5 | eyes 5 |
| behind-this-door | HALT | 4 | eyes 2, fingers play 2 |
| cliche-cabinet | HALT | 4 | eyes 2, top floor 2 |
| cliche-cowpaths | HALT | 4 | eyes 4 |
| how-an-idea-travels | HALT | 4 | eyes 4 |
| the-compound-capstone | HALT | 4 | fingers play 4 |
| the-console | HALT | 4 | eyes 1, feedback floor 3 |
| flash-ballast | HALT | 3 | eyes 2, fingers play 1 |
| play-the-semester-flash | HALT | 3 | eyes 1, fingers play 2 |
| reading-lamp | HALT | 3 | eyes 3 |
| sandbags | HALT | 3 | eyes 3 |
| table-four | HALT | 3 | eyes 3 |
| writerly-moves-deck | HALT | 3 | eyes 3 |
| course-river | HALT | 2 | eyes 2 |
| mail-drop | HALT | 2 | eyes 2 |
| the-viscosity | HALT | 1 | eyes 1 |
| funny-boneys-factory | PASS | 0 | none |
| sticker-price | PASS | 0 | none |
| the-asking-room | PASS | 0 | none |
| xenos-loteria | PASS | 0 | none |
| xenos-mail-drop | PASS | 0 | none |
| xenos-triangulate | PASS | 0 | none |
| your-rp-world | PASS | 0 | none |

## First blocking line per sense

### cliche-city
- **fingers play:** HALT  P3 shallow: never reached overScreen
- **top floor:** HALT T1 iphone: 10 buried text: se-version "· v16 75e938c" under tsp-rot; SPAN "75e938c" under tsp-rot
- **eyes:** CLIPPED_TEXT [default] p.rules "Each slab is one cliché; its" is cut off by 132px inside div (244px box holdin

### cliche-field
- **fingers play:** HALT  P3 shallow: never reached winScreen, overScreen
- **top floor:** HALT T1 iphone: 1 buried text: SPAN "75e938c" under rk
- **eyes:** CLIPPED_TEXT [default] div.hud-item "Cleared" is cut off by 139px inside div (250px box holding 397px of conte

### cliche-line
- **fingers play:** HALT  P3 shallow: never reached waveScreen, overScreen
- **top floor:** HALT T1 iphone: 7 buried text: hud-item "Cut0" under lede; hud-item gold "Line1" under tsp-rot
- **eyes:** CLIPPED_TEXT [default] div.hud-item "Cut" is cut off by 102px inside div (239px box holding 349px of content).

### ai-resilient-assignment
- **eyes:** TOKEN_ROLE --brass-ink is BOTH text and decoration. Light may be dim; text may not. Split it.

### fys_fys-treasure-trove
- **eyes:** CONTRAST [default] text "EN090" = 1.5:1 on IMAGE/GRADIENT (floor 4.5)

### row-k-dress-rehearsal
- **eyes:** TOKEN_ROLE --ink is BOTH text and decoration. Light may be dim; text may not. Split it.

### dad-energy
- **eyes:** TOKEN_ROLE --ink is BOTH text and decoration. Light may be dim; text may not. Split it.

### play-the-semester
- **fingers play:** HALT  P2 path in view: 'WORKSHOP 3 · WEEKS 4–5The 10-Minute PlayTension on a small s' (river -> w3) needed a s
- **eyes:** TOKEN_ROLE --accent-strong is BOTH text and decoration. Light may be dim; text may not. Split it.

### close-the-loop
- **eyes:** TOKEN_ROLE --cool-ink is BOTH text and decoration. Light may be dim; text may not. Split it.

### reading-the-fireground
- **eyes:** OBSCURED [default] focused a "Skip to content" is more than half hidden under header (SC 2.4.11). Add scroll-p

### trail-notes
- **eyes:** ESCAPED_TEXT [default x2.0] div.d "Fly Boston (BOS) to Ashevill" leaves div.day by 15px on the X axis. A word 

### whose-draft
- **eyes:** OBSCURED [default] focused button "STEP ONE

### kireji-pond
- **feel:** HALT F5 BROKEN_MOTION escaped the page: ellipse at 813,583
- **eyes:** CONTRAST [default] tspan "ち" = 2.9:1 on IMAGE/GRADIENT (floor 3.0)

### real-cost
- **eyes:** TOKEN_ROLE --brass-fill is BOTH text and decoration. Light may be dim; text may not. Split it.

### who-holds-the-room
- **eyes:** TOKEN_ROLE --clay-ink is BOTH text and decoration. Light may be dim; text may not. Split it.

### choose-your-leader-v7
- **fingers play:** HALT  P2 path in view: 'The room goes quiet. Listen.' (s-room -> s-address) needed a scroll
- **eyes:** TOKEN_ROLE --bg is BOTH text and decoration. Light may be dim; text may not. Split it.

### score-the-room
- **eyes:** TOKEN_ROLE --brass-ink is BOTH text and decoration. Light may be dim; text may not. Split it.

### cliche-hunter
- **fingers play:** HALT  P2 path in view: 'Take the impression' (s-set -> s-print) needed a scroll
- **eyes:** CONTRAST [default] h1 "Cliché Hunter" = 1.0:1 on IMAGE/GRADIENT (floor 3.0)

### found
- **fingers play:** HALT  P2 path in view: 'Take these three to the table' (s-shelf -> s-table) needed a scroll
- **eyes:** CONTRAST [default] h1 "Found" = 1.0:1 on IMAGE/GRADIENT (floor 3.0)

### the-tell
- **fingers play:** HALT  P1 verb in view: core verb 'A prior reader tagged this. Call the move: where it had hung' needed a scrol
- **eyes:** IMAGE_FLOOR [default] first screen is 21% image (floor 50). 2 scene element(s): svg, svg. Scene-first is a flo

### update-the-model
- **eyes:** TOKEN_ROLE --cool-ink is BOTH text and decoration. Light may be dim; text may not. Split it.

### workshop-wall
- **eyes:** TOKEN_ROLE --accent is BOTH text and decoration. Light may be dim; text may not. Split it.

### behind-this-door
- **fingers play:** HALT  P2 path in view: 'Knock: World Doors' (title -> round) needed a scroll
- **eyes:** TOKEN_ROLE --brass is BOTH text and decoration. Light may be dim; text may not. Split it.

### cliche-cabinet
- **top floor:** HALT T1 iphone: 3 buried text: se-home "Studio" under rotate; se-home "Cabinet" under rotate
- **eyes:** ESCAPED_TEXT [default x1.5] div.studio "Tight Spiral Studios" leaves div.marquee by 24px on the X axis. A word

### cliche-cowpaths
- **eyes:** TOKEN_ROLE --accent-strong is BOTH text and decoration. Light may be dim; text may not. Split it.

### how-an-idea-travels
- **eyes:** CONTRAST [default] text "?" = 2.1:1 on IMAGE/GRADIENT (floor 4.5)

### the-compound-capstone
- **fingers play:** HALT  P2 path in view: 'Set out →' (compound -> st1) needed a scroll

### the-console
- **feedback floor:** HALT F2 founder-iphone tap 1: no on-screen receipt for this tap (got 'Boost 1: you delivered Mom’s comment: “B
- **eyes:** ESCAPED_TEXT [default x2.0] span.tsp-labchip "LAB" leaves header.se-chrome by 60px on the X axis. A word outsi

### flash-ballast
- **fingers play:** HALT  P2 path in view: 'Walk up to the balloon →' (scene -> play) needed a scroll
- **eyes:** TOKEN_ROLE --accent-strong is BOTH text and decoration. Light may be dim; text may not. Split it.

### play-the-semester-flash
- **fingers play:** HALT  P2 path in view: 'Open what fits →' (student -> unlock) needed a scroll
- **eyes:** TOKEN_ROLE --accent2 is BOTH text and decoration. Light may be dim; text may not. Split it.

### reading-lamp
- **eyes:** TOKEN_ROLE --ink is BOTH text and decoration. Light may be dim; text may not. Split it.

### sandbags
- **eyes:** TOKEN_ROLE --ink is BOTH text and decoration. Light may be dim; text may not. Split it.

### table-four
- **eyes:** CONTRAST [default] text "BAR" = 1.0:1 on IMAGE/GRADIENT (floor 4.5)

### writerly-moves-deck
- **eyes:** TOKEN_ROLE --bg is BOTH text and decoration. Light may be dim; text may not. Split it.

### course-river
- **eyes:** TOKEN_ROLE --accent-strong is BOTH text and decoration. Light may be dim; text may not. Split it.

### mail-drop
- **eyes:** CONTRAST [default] h1 "Mail Drop" = 1.0:1 on IMAGE/GRADIENT (floor 3.0)

### the-viscosity
- **eyes:** IMAGE_FLOOR [default] first screen is 0% image (floor 50). 1 scene element(s): svg. Scene-first is a floor, no


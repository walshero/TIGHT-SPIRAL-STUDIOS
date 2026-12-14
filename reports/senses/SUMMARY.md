# Studio Senses: play-lane run

27 builds. 1 pass all senses.

| Build | Verdict | Blocking findings | By sense |
|---|---|---|---|
| review-cliche-city | HALT | 15 | eyes 13, top floor 2 |
| review-cliche-line | HALT | 11 | eyes 8, fingers play 1, top floor 2 |
| review-cliche-field | HALT | 10 | eyes 7, fingers play 1, top floor 2 |
| review-ai-resilient-assignment | HALT | 9 | eyes 9 |
| review-play-the-semester | HALT | 9 | eyes 7, fingers play 2 |
| review-reading-the-fireground | HALT | 8 | eyes 8 |
| review-dad-energy | HALT | 7 | eyes 7 |
| review-row-k-dress-rehearsal | HALT | 7 | eyes 7 |
| review-close-the-loop | HALT | 6 | eyes 6 |
| review-real-cost | HALT | 5 | eyes 5 |
| review-choose-your-leader-v7 | HALT | 4 | fingers play 4 |
| review-who-holds-the-room | HALT | 4 | eyes 4 |
| review-whose-draft | HALT | 4 | eyes 4 |
| review-behind-this-door | HALT | 3 | eyes 1, fingers play 2 |
| review-cliche-hunter | HALT | 3 | eyes 1, fingers play 2 |
| review-how-an-idea-travels | HALT | 3 | eyes 3 |
| review-workshop-wall | HALT | 3 | eyes 3 |
| review-cliche-cowpaths | HALT | 2 | eyes 2 |
| review-flash-ballast | HALT | 2 | eyes 1, fingers play 1 |
| review-play-the-semester-flash | HALT | 2 | fingers play 2 |
| review-score-the-room | HALT | 2 | eyes 2 |
| review-update-the-model | HALT | 2 | eyes 2 |
| review-course-river | HALT | 1 | eyes 1 |
| review-found | HALT | 1 | fingers play 1 |
| review-reading-lamp | HALT | 1 | eyes 1 |
| review-sandbags | HALT | 1 | eyes 1 |
| review-writerly-moves-deck | PASS | 0 | none |

## First blocking line per sense

### review-cliche-city
- **top floor:** HALT T1 iphone: 8 buried text: SPAN "Last updated December 14, 2026" under screen; se-version "· v16 75e938c" 
- **eyes:** CLIPPED_TEXT [default] a "‹ Cabinet" is cut off by 468px inside div (244px box holding 240px of content). Text

### review-cliche-line
- **fingers play:** HALT  P3 shallow: never reached waveScreen, overScreen
- **top floor:** HALT T1 iphone: 5 buried text: hud-item "Cut0" under screen; hud-item gold "Line1" under screen
- **eyes:** CLIPPED_TEXT [default] a "‹ Cabinet" is cut off by 509px inside div (239px box holding 235px of content). Text

### review-cliche-field
- **fingers play:** HALT  P3 shallow: never reached winScreen, overScreen
- **top floor:** HALT T1 iphone: 1 buried text: SPAN "75e938c" under rk
- **eyes:** CLIPPED_TEXT [default] a "‹ Cabinet" is cut off by 268px inside div (250px box holding 246px of content). Text

### review-ai-resilient-assignment
- **eyes:** TOUCH_TARGET [default] input 308x37px (floor 44)

### review-play-the-semester
- **fingers play:** HALT  P2 path in view: 'WORKSHOP 3 · WEEKS 4–5The 10-Minute PlayTension on a small s' (river -> w3) needed a s
- **eyes:** ESCAPED_TEXT [default x2.0] span.tsp-labchip "LAB" leaves header.se-chrome by 40px on the X axis. A word outsi

### review-reading-the-fireground
- **eyes:** OBSCURED [default] focused a "Skip to content" is more than half hidden under header (SC 2.4.11). Add scroll-p

### review-dad-energy
- **eyes:** FOCUS [default] button has no visible focus ring

### review-row-k-dress-rehearsal
- **eyes:** STOP_SEPARATION '(default)' and 'scene-fear' differ by only 0.000 luminance (floor 0.12). A knob that changes 

### review-close-the-loop
- **eyes:** IMAGE_FLOOR [default] first screen is 0% image (floor 50). 1 scene element(s): svg. Scene-first is a floor, no

### review-real-cost
- **eyes:** TOUCH_TARGET [default] input 268x26px (floor 44)

### review-choose-your-leader-v7
- **fingers play:** HALT  P2 path in view: 'The room goes quiet. Listen.' (s-room -> s-address) needed a scroll

### review-who-holds-the-room
- **eyes:** FOCUS [default] button.btn has no visible focus ring

### review-whose-draft
- **eyes:** OBSCURED [default] focused button "STEP ONE

### review-behind-this-door
- **fingers play:** HALT  P2 path in view: 'Knock: World Doors' (title -> round) needed a scroll
- **eyes:** ESCAPED_TEXT [default x2.0] span.tsp-labchip "LAB" leaves header.se-chrome by 40px on the X axis. A word outsi

### review-cliche-hunter
- **fingers play:** HALT  P2 path in view: 'Take the impression' (s-set -> s-print) needed a scroll
- **eyes:** ESCAPED_TEXT [default x2.0] p.kick "Six poems came back from the" leaves div.stage by 120px on the Y axis. A w

### review-how-an-idea-travels
- **eyes:** CONTRAST [default] text "?" = 1.0:1 on IMAGE/GRADIENT (floor 4.5)

### review-workshop-wall
- **eyes:** ESCAPED_TEXT [default x2.0] div.name "Implication" leaves div.head by 12px on the X axis. A word outside its b

### review-cliche-cowpaths
- **eyes:** ESCAPED_TEXT [default x1.5] div.studio "Tight Spiral Studios" leaves div.marquee by 47px on the X axis. A word

### review-flash-ballast
- **fingers play:** HALT  P2 path in view: 'Walk up to the balloon →' (scene -> play) needed a scroll
- **eyes:** ESCAPED_TEXT [default x2.0] span.tsp-labchip "LAB" leaves header.se-chrome by 40px on the X axis. A word outsi

### review-play-the-semester-flash
- **fingers play:** HALT  P2 path in view: 'Open what fits →' (student -> unlock) needed a scroll

### review-score-the-room
- **eyes:** FOCUS [default] button.btn has no visible focus ring

### review-update-the-model
- **eyes:** FOCUS [default] button.btn has no visible focus ring

### review-course-river
- **eyes:** ESCAPED_TEXT [default x2.0] span.tsp-labchip "LAB" leaves header.se-chrome by 40px on the X axis. A word outsi

### review-found
- **fingers play:** HALT  P3 shallow: never reached s-table, s-poem

### review-reading-lamp
- **eyes:** ESCAPED_TEXT [default x2.0] h1 "READING LAMP" leaves div by 3px on the X axis. A word outside its box is a wor

### review-sandbags
- **eyes:** ESCAPED_TEXT [default x2.0] p "Sandbags, a Tight Spiral Stu" leaves div.foot by 29px on the X axis. A word out

